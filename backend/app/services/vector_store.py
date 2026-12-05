from typing import List, Dict, Any, Optional
import uuid
import numpy as np
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, text
from app.core.config import settings
from app.core.logging import logger
from app.services.embeddings import EMBEDDING_DIM

try:
    from qdrant_client import QdrantClient
    from qdrant_client.http import models as qmodels
except ImportError:
    QdrantClient = None
    qmodels = None


class VectorStoreService:
    def __init__(self):
        self.collection_name = settings.QDRANT_COLLECTION
        self.client = None
        self.backend_mode = "python_cosine"
        self.last_error: Optional[str] = None
        self._memory_vectors: Dict[str, Dict[str, Any]] = {}
        self._init_client()

    def _init_client(self) -> None:
        if QdrantClient is None:
            self.last_error = "qdrant-client package not installed"
            return

        # 1. Try external Qdrant HTTP/gRPC server if configured/running
        try:
            remote_client = QdrantClient(
                url=settings.QDRANT_URL,
                api_key=settings.QDRANT_API_KEY or None,
                timeout=1.5,
                check_compatibility=False,
            )
            remote_client.get_collections()
            self.client = remote_client
            self.backend_mode = "qdrant_server"
            self.last_error = None
            self._ensure_collection()
            logger.info(f"Connected to Qdrant server at {settings.QDRANT_URL} (collection={self.collection_name}).")
            return
        except Exception as e:
            logger.info(f"Qdrant HTTP server unavailable ({type(e).__name__}). Trying persistent local Qdrant storage.")

        # 2. Try persistent local disk-backed Qdrant storage (survives restarts without Docker)
        try:
            local_path = getattr(settings, "QDRANT_LOCAL_PATH", None)
            if local_path:
                import os
                os.makedirs(local_path, exist_ok=True)
                local_client = QdrantClient(path=local_path)
                local_client.get_collections()
                self.client = local_client
                self.backend_mode = "qdrant_local_persistent"
                self.last_error = None
                self._ensure_collection()
                logger.info(f"Initialized persistent local Qdrant store at '{local_path}' (collection={self.collection_name}).")
                return
        except Exception as local_e:
            logger.info(f"Local persistent Qdrant lock/init notice ({type(local_e).__name__}). Initializing embedded Qdrant memory store.")

        # 3. Embedded in-memory Qdrant fallback
        try:
            mem_client = QdrantClient(":memory:")
            self.client = mem_client
            self.backend_mode = "qdrant_memory"
            self.last_error = None
            self._ensure_collection()
            logger.info(f"Initialized in-memory Qdrant store (collection={self.collection_name}).")
        except Exception as inner_e:
            self.backend_mode = "python_cosine"
            self.last_error = f"Qdrant init failed: {inner_e}"
            logger.warning(f"In-memory Qdrant init failed: {inner_e}. Using Python cosine engine.")
            self.client = None

    def is_qdrant_active(self) -> bool:
        return self.client is not None

    def get_collection_count(self) -> int:
        if not self.client:
            return len(self._memory_vectors)
        try:
            info = self.client.get_collection(self.collection_name)
            return int(getattr(info, "points_count", 0) or 0)
        except Exception:
            try:
                cnt = self.client.count(collection_name=self.collection_name)
                return int(getattr(cnt, "count", 0) or 0)
            except Exception:
                return 0

    def get_status_snapshot(self) -> Dict[str, Any]:
        pts = self.get_collection_count()
        return {
            "provider": "Qdrant Vector Database",
            "mode": self.backend_mode,
            "status": "active" if (self.client is not None and pts > 0) else ("initialized_empty" if self.client is not None else "fallback"),
            "connected": self.client is not None,
            "collection": self.collection_name,
            "vector_count": pts,
            "url": settings.QDRANT_URL if self.backend_mode == "qdrant_server" else getattr(settings, "QDRANT_LOCAL_PATH", ":memory:"),
            "last_error": self.last_error,
        }

    def close(self) -> None:
        if self.client is not None:
            try:
                self.client.close()
            except Exception:
                pass

    async def sync_from_database(self, db: AsyncSession, force: bool = False) -> int:
        """
        Ensures Qdrant vector index stays synchronized with all completed document_chunks
        stored in SQLAlchemy DB (PostgreSQL/SQLite).
        """
        if not self.client or not qmodels:
            return 0

        from app.models.document import Document, DocumentChunk
        stmt = select(
            DocumentChunk.id,
            DocumentChunk.document_id,
            DocumentChunk.chunk_index,
            DocumentChunk.chunk_text,
            DocumentChunk.page_number,
            DocumentChunk.embedding,
            DocumentChunk.meta_info,
            DocumentChunk.vector_reference,
            Document.document_name,
        ).join(Document, Document.id == DocumentChunk.document_id).where(
            Document.processing_status == "completed",
            DocumentChunk.embedding.is_not(None),
        )
        rows = (await db.execute(stmt)).all()
        if not rows:
            return 0

        existing_pts = self.get_collection_count()
        if not force and existing_pts >= len(rows):
            return existing_pts

        chunks_payload = []
        for cid, doc_id, cidx, ctext, pnum, emb, minfo, vref, dname in rows:
            if not emb:
                continue
            pid = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"agriai-chunk-{cid}"))
            vec = [float(x) for x in emb]
            chunks_payload.append({
                "point_id": pid,
                "vector": vec,
                "payload": {
                    "chunk_id": cid,
                    "document_id": doc_id,
                    "document_name": dname or "Agricultural Manual",
                    "chunk_index": cidx,
                    "page_number": pnum or 1,
                    "text": ctext or "",
                    "meta_info": minfo or {},
                },
            })

        # Upsert in clean batches of 64
        for start in range(0, len(chunks_payload), 64):
            self.upsert_chunks(chunks_payload[start : start + 64])

        final_cnt = self.get_collection_count()
        logger.info(f"Synchronized {len(chunks_payload)} chunks into Qdrant ({self.backend_mode}, points={final_cnt}).")
        return final_cnt

    def _ensure_collection(self) -> None:
        """Ensures the vector collection exists in Qdrant with 384 dimensions and Cosine distance."""
        if not self.client or not qmodels:
            return
        try:
            collections = self.client.get_collections().collections
            exists = any(c.name == self.collection_name for c in collections)
            if not exists:
                logger.info(f"Creating vector collection '{self.collection_name}' (dim={EMBEDDING_DIM})...")
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=qmodels.VectorParams(
                        size=EMBEDDING_DIM,
                        distance=qmodels.Distance.COSINE,
                    ),
                )
        except Exception as e:
            logger.warning(f"Error ensuring Qdrant collection: {e}")

    def delete_document_vectors(self, document_id: int) -> None:
        """Deletes vectors for a document from memory cache and Qdrant."""
        to_del = [
            pid for pid, d in self._memory_vectors.items()
            if d.get("payload", {}).get("document_id") == document_id
        ]
        for pid in to_del:
            self._memory_vectors.pop(pid, None)

        if self.client and qmodels:
            try:
                self.client.delete(
                    collection_name=self.collection_name,
                    points_selector=qmodels.Filter(
                        must=[
                            qmodels.FieldCondition(
                                key="document_id",
                                match=qmodels.MatchValue(value=document_id),
                            )
                        ]
                    ),
                )
            except Exception as e:
                logger.debug(f"Failed to delete Qdrant points for doc {document_id}: {e}")

    def upsert_chunks(self, chunks_data: List[Dict[str, Any]]) -> List[str]:
        """
        Upserts chunk vectors and payload.
        Each item has 'vector' (List[float]) and 'payload' (dict).
        Returns list of point IDs.
        """
        if not chunks_data:
            return []

        point_ids = []

        # Store in in-memory dict as guaranteed local fallback
        for item in chunks_data:
            point_id = item.get("point_id") or str(uuid.uuid4())
            point_ids.append(point_id)
            self._memory_vectors[point_id] = {
                "vector": np.array(item["vector"], dtype=np.float32),
                "payload": item["payload"],
            }

        # Also sync to Qdrant if active
        if self.client and qmodels:
            try:
                points = [
                    qmodels.PointStruct(
                        id=pid,
                        vector=item["vector"],
                        payload=item["payload"],
                    )
                    for pid, item in zip(point_ids, chunks_data)
                ]
                self.client.upsert(
                    collection_name=self.collection_name,
                    points=points,
                )
            except Exception as e:
                logger.warning(f"Could not upsert into Qdrant: {e}. Fallback cache updated.")

        return point_ids

    def search_chunks(
        self,
        query_vector: List[float],
        limit: int = 5,
        score_threshold: float = 0.20,
        allowed_doc_ids: Optional[List[int]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Searches Qdrant or memory cache for top matching chunks given a query vector.
        """
        # Try Qdrant if active
        if self.client and qmodels:
            try:
                filter_query = None
                if allowed_doc_ids is not None:
                    filter_query = qmodels.Filter(
                        should=[
                            qmodels.FieldCondition(
                                key="document_id",
                                match=qmodels.MatchValue(value=doc_id),
                            )
                            for doc_id in allowed_doc_ids
                        ]
                    )

                results = self.client.query_points(
                    collection_name=self.collection_name,
                    query=query_vector,
                    limit=limit,
                    score_threshold=score_threshold,
                    query_filter=filter_query,
                )

                scored_chunks = []
                for point in results.points:
                    scored_chunks.append({
                        "point_id": point.id,
                        "score": point.score,
                        "document_id": point.payload.get("document_id"),
                        "chunk_id": point.payload.get("chunk_id"),
                        "chunk_index": point.payload.get("chunk_index"),
                        "page_number": point.payload.get("page_number", 1),
                        "text": point.payload.get("text") or point.payload.get("chunk_text") or "",
                        "document_name": point.payload.get("document_name", "Agricultural Manual"),
                        "meta_info": point.payload.get("meta_info") or {},
                    })
                if scored_chunks:
                    return scored_chunks
            except Exception as e:
                logger.debug(f"Qdrant query failed: {e}. Using local vector search.")

        # In-memory cosine search fallback
        q_vec = np.array(query_vector, dtype=np.float32)
        q_norm = np.linalg.norm(q_vec)
        if q_norm == 0:
            return []

        scored = []
        for pid, data in self._memory_vectors.items():
            payload = data["payload"]
            doc_id = payload.get("document_id")
            if allowed_doc_ids is not None and doc_id not in allowed_doc_ids:
                continue

            v = data["vector"]
            v_norm = np.linalg.norm(v)
            if v_norm == 0:
                continue
            cos_sim = float(np.dot(q_vec, v) / (q_norm * v_norm))
            if cos_sim >= score_threshold:
                scored.append({
                    "point_id": pid,
                    "score": cos_sim,
                    "document_id": doc_id,
                    "chunk_id": payload.get("chunk_id"),
                    "chunk_index": payload.get("chunk_index"),
                    "page_number": payload.get("page_number", 1),
                    "text": payload.get("text") or payload.get("chunk_text") or "",
                    "document_name": payload.get("document_name", "Agricultural Manual"),
                    "meta_info": payload.get("meta_info") or {},
                })

        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:limit]

    async def search_pgvector(
        self,
        db: AsyncSession,
        query_vector: List[float],
        limit: int = 5,
        score_threshold: float = 0.20,
        allowed_doc_ids: Optional[List[int]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Direct pgvector SQL similarity search on PostgreSQL document_chunks table:
        SELECT ... ORDER BY embedding <=> '[...]'
        Falls back seamlessly to search_chunks if pgvector is not configured or query fails.
        """
        try:
            from app.models.document import Document, DocumentChunk
            # Check if current DB dialect is PostgreSQL
            bind = db.get_bind()
            dialect = bind.dialect.name if hasattr(bind, "dialect") else ""

            if dialect == "postgresql":
                # Check pgvector cosine distance
                str_vec = "[" + ",".join(str(f) for f in query_vector) + "]"
                doc_filter = ""
                params = {"qvec": str_vec, "limit": limit}
                if allowed_doc_ids:
                    doc_filter = "AND c.document_id = ANY(:allowed_ids)"
                    params["allowed_ids"] = allowed_doc_ids

                sql = text(f"""
                    SELECT c.id, c.document_id, c.chunk_index, c.chunk_text, c.page_number,
                           d.document_name,
                           1 - (c.embedding <=> :qvec) AS similarity
                    FROM document_chunks c
                    JOIN documents d ON d.id = c.document_id
                    WHERE c.embedding IS NOT NULL {doc_filter}
                    ORDER BY c.embedding <=> :qvec
                    LIMIT :limit
                """)
                res = await db.execute(sql, params)
                rows = res.mappings().all()
                results = []
                for r in rows:
                    sim = float(r["similarity"]) if r["similarity"] is not None else 0.0
                    if sim >= score_threshold:
                        results.append({
                            "chunk_id": r["id"],
                            "document_id": r["document_id"],
                            "chunk_index": r["chunk_index"],
                            "page_number": r["page_number"],
                            "text": r["chunk_text"],
                            "document_name": r["document_name"],
                            "score": sim,
                        })
                if results:
                    return results
        except Exception as e:
            logger.info(f"pgvector query bypass ({e}), falling back to vector store service.")

        # Fallback: If in-memory vectors are empty or incomplete, load directly from SQL database document_chunks
        try:
            from app.models.document import Document, DocumentChunk
            stmt = select(
                DocumentChunk.id,
                DocumentChunk.document_id,
                DocumentChunk.chunk_index,
                DocumentChunk.chunk_text,
                DocumentChunk.page_number,
                DocumentChunk.embedding,
                Document.document_name,
            ).join(Document, Document.id == DocumentChunk.document_id)
            if allowed_doc_ids:
                stmt = stmt.where(DocumentChunk.document_id.in_(allowed_doc_ids))
            
            db_chunks = (await db.execute(stmt)).all()
            if db_chunks:
                q_vec = np.array(query_vector, dtype=np.float32)
                q_norm = np.linalg.norm(q_vec)
                scored = []
                for cid, doc_id, cidx, ctext, pnum, emb, dname in db_chunks:
                    if emb is None:
                        continue
                    v = np.array(emb, dtype=np.float32)
                    v_norm = np.linalg.norm(v)
                    if v_norm == 0 or q_norm == 0:
                        continue
                    cos_sim = float(np.dot(q_vec, v) / (q_norm * v_norm))
                    if cos_sim >= score_threshold:
                        scored.append({
                            "chunk_id": cid,
                            "document_id": doc_id,
                            "chunk_index": cidx,
                            "page_number": pnum,
                            "text": ctext,
                            "document_name": dname,
                            "score": cos_sim,
                        })
                scored.sort(key=lambda x: x["score"], reverse=True)
                if scored:
                    return scored[:limit]
        except Exception as dbe:
            logger.debug(f"Direct DB chunk search fallback notice: {dbe}")

        return self.search_chunks(
            query_vector=query_vector,
            limit=limit,
            score_threshold=score_threshold,
            allowed_doc_ids=allowed_doc_ids,
        )


vector_store = VectorStoreService()
