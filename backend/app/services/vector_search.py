from typing import List, Dict, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_

from app.models.document import Document, DocumentChunk
from app.services.embeddings import EmbeddingService
from app.services.vector_store import vector_store
from app.services.hybrid_search import HybridSearchService
from app.core.config import settings
from app.core.logging import logger


class VectorSearchService:
    @staticmethod
    async def search_agricultural_context(
        query: str,
        user_id: int,
        user_role: str,
        db: AsyncSession,
        limit: Optional[int] = None,
        threshold: Optional[float] = None,
        category: Optional[str] = None,
        crop: Optional[str] = None,
        preferred_language: str = "English",
    ) -> List[Dict[str, Any]]:
        """
        1. Validates farmer query.
        2. Determines accessible documents based on user roles and permissions.
        3. Generates 384-dimensional query vector.
        4. Runs semantic retrieval via pgvector / vector store.
        5. If Hybrid Search is enabled, fuses semantic hits with BM25 lexical scores.
        6. Applies metadata filtering (category, crop).
        7. Returns grounded chunks with document names and page numbers.
        """
        if not query or not query.strip():
            return []

        top_k = limit or settings.RAG_TOP_K
        sim_threshold = threshold or settings.RAG_SIMILARITY_THRESHOLD

        # 1. Fetch accessible documents based on role
        allowed_ids = []
        accessible_docs: Dict[int, str] = {}
        try:
            if user_role == "admin":
                stmt = select(Document.id, Document.document_name).where(
                    Document.processing_status == "completed"
                )
            else:
                stmt = select(Document.id, Document.document_name).where(
                    Document.processing_status == "completed",
                    or_(
                        Document.is_public == True,
                        Document.uploaded_by == user_id,
                    ),
                )
            doc_result = await db.execute(stmt)
            rows = doc_result.all()
            accessible_docs = {row.id: row.document_name for row in rows}
            allowed_ids = list(accessible_docs.keys())
        except Exception as e:
            logger.warning(f"Could not load accessible documents from DB: {e}. Using global fallback.")
            allowed_ids = None

        if allowed_ids is not None and len(allowed_ids) == 0:
            logger.info("No completed documents accessible for user.")
            return []

        # 2. Encode farmer query
        query_vector = EmbeddingService.embed_text(query.strip())

        # 3. Dense semantic search (prefer Qdrant when VECTOR_DB_TYPE == 'qdrant', else pgvector/SQL)
        semantic_hits: List[Dict[str, Any]] = []
        dense_limit = max(top_k * 8, 36)
        dense_thresh = min(0.10, sim_threshold * 0.5)

        if settings.VECTOR_DB_TYPE.lower() == "qdrant" and vector_store.is_qdrant_active():
            if vector_store.get_collection_count() == 0:
                await vector_store.sync_from_database(db)
            semantic_hits = vector_store.search_chunks(
                query_vector=query_vector,
                limit=dense_limit,
                score_threshold=dense_thresh,
                allowed_doc_ids=allowed_ids if allowed_ids else None,
            )

        if not semantic_hits:
            semantic_hits = await vector_store.search_pgvector(
                db=db,
                query_vector=query_vector,
                limit=dense_limit,
                score_threshold=dense_thresh,
                allowed_doc_ids=allowed_ids if allowed_ids else None,
            )

        # 4. Hybrid Search Fusion if enabled
        if settings.RAG_HYBRID_SEARCH and (semantic_hits or accessible_docs):
            # Query accessible candidate chunks from DB for accurate BM25 + metadata scoring
            candidate_chunks = []
            try:
                c_stmt = select(DocumentChunk, Document.document_name).join(
                    Document, Document.id == DocumentChunk.document_id
                )
                if allowed_ids is not None:
                    c_stmt = c_stmt.where(DocumentChunk.document_id.in_(allowed_ids))
                c_res = await db.execute(c_stmt)
                for c_obj, d_name in c_res.all():
                    candidate_chunks.append({
                        "chunk_id": c_obj.id,
                        "document_id": c_obj.document_id,
                        "document_name": d_name,
                        "chunk_index": c_obj.chunk_index,
                        "chunk_text": c_obj.chunk_text,
                        "text": c_obj.chunk_text,
                        "page_number": c_obj.page_number,
                        "meta_info": c_obj.meta_info or {},
                    })
            except Exception as e:
                logger.debug(f"Candidate chunks DB lookup: {e}")

            if not candidate_chunks:
                candidate_chunks = semantic_hits

            final_results = HybridSearchService.combine_results(
                semantic_hits=semantic_hits,
                all_candidate_chunks=candidate_chunks,
                query=query.strip(),
                semantic_weight=0.65,
                lexical_weight=0.35,
                top_k=top_k,
                threshold=sim_threshold,
                category_filter=category,
                crop_filter=crop,
                preferred_language=preferred_language,
            )
        else:
            final_results = semantic_hits[:top_k]

        # 5. Ensure document names and page numbers are verified
        for item in final_results:
            doc_id = item.get("document_id")
            if doc_id and doc_id in accessible_docs:
                item["document_name"] = accessible_docs[doc_id]
            if not item.get("document_name"):
                item["document_name"] = "ICAR Agricultural Guide"
            item["similarity_score"] = float(item.get("score") or 0.0)

        logger.info(f"VectorSearchService returning {len(final_results)} chunks for query: '{query[:40]}'")
        return final_results
