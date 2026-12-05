import os
import re
import uuid
from typing import List, Optional
from pathlib import Path

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File,
    Form,
    BackgroundTasks,
    status,
    Query,
)
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_

from fastapi.responses import FileResponse
from app.database.connection import get_db
from app.models.user import User
from app.models.document import Document, DocumentChunk
from app.schemas.document import DocumentResponse, DocumentProcessResponse
from app.api.deps import get_current_user, get_optional_current_user, require_admin
from app.core.config import settings
from app.core.logging import logger
from app.workers.document_worker import ingest_document
from app.services.vector_store import vector_store

router = APIRouter(prefix="/documents", tags=["Documents & Ingestion"])

MAX_FILE_SIZE_BYTES = 25 * 1024 * 1024  # 25 MB


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".doc", ".txt", ".md"}


def sanitize_filename(filename: str) -> str:
    """Strips path traversal sequences and dangerous characters."""
    clean = Path(filename).name
    clean = re.sub(r"[^\w\s.-]", "", clean).strip()
    return clean or "document.pdf"


@router.post(
    "/upload",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Upload an agricultural document (PDF, DOCX, TXT)",
    description="Uploads a PDF, DOCX, or TXT file, stores it securely, creates a database record, and queues ingestion.",
)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(..., description="Agricultural document to ingest"),
    is_public: bool = Form(True, description="Whether document is public or private"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    # 1. Validate file extension
    original_name = file.filename or "uploaded_document.pdf"
    file_ext = Path(original_name).suffix.lower()
    if file_ext not in SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file format '{file_ext}'. Supported formats: PDF, DOCX, DOC, TXT.",
        )

    # 3. Read content and check size limit
    content = await file.read()
    file_size = len(content)
    if file_size == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded PDF file is empty (0 bytes).",
        )
    if file_size > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File exceeds maximum allowed size of 25MB (Received {file_size / (1024*1024):.2f}MB).",
        )

    # 4. Generate safe unique filename to prevent path traversal and collisions
    clean_name = sanitize_filename(original_name)
    unique_filename = f"{uuid.uuid4().hex}_{clean_name}"
    save_path = Path(settings.UPLOAD_DIR) / unique_filename

    # Save to disk
    with open(save_path, "wb") as f:
        f.write(content)

    # 5. Determine public/private scope (only admin can publish system-wide public docs; farmers upload private docs)
    effective_is_public = is_public if current_user.role == "admin" else False

    # 6. Create Document record in MySQL
    doc = Document(
        document_name=clean_name,
        file_path=str(save_path),
        file_type=file.content_type or f"application/{file_ext.lstrip('.')}",
        file_size=file_size,
        uploaded_by=current_user.id,
        is_public=effective_is_public,
        processing_status="pending",
    )
    db.add(doc)
    await db.commit()
    await db.refresh(doc)

    logger.info(f"User {current_user.email} uploaded document ID {doc.id} ('{clean_name}')")

    # 7. Queue background ingestion (does not block HTTP response)
    background_tasks.add_task(ingest_document, doc.id)

    res = DocumentResponse.model_validate(doc)
    res.total_chunks = 0
    return res


def _format_library_item(doc: Document, total_chunks: int) -> dict:
    meta = doc.meta_info if isinstance(doc.meta_info, dict) else {}
    size_mb = round((doc.file_size or 0) / (1024 * 1024), 2) if doc.file_size else 0.05
    size_str = f"{size_mb} MB" if size_mb >= 0.1 else f"{max(1, round((doc.file_size or 4096) / 1024))} KB"
    return {
        "id": doc.id,
        "name": doc.document_name,
        "document_name": doc.document_name,
        "title": meta.get("title") or doc.document_name.replace("_", " ").replace(".pdf", ""),
        "category": meta.get("category") or "Crop Production",
        "crop": meta.get("crop") or "general",
        "topic": meta.get("topic") or "general",
        "language": meta.get("language") or "English",
        "publisher": meta.get("publisher") or "ICAR / Research Extension",
        "source_url": meta.get("source_url") or "https://icar.org.in",
        "publication_date": meta.get("publication_date") or "2024",
        "relative_path": meta.get("relative_path") or "",
        "pages": meta.get("total_pages") or max(1, total_chunks // 2),
        "total_chunks": total_chunks,
        "processing_status": doc.processing_status,
        "size": size_str,
        "is_public": doc.is_public,
    }


@router.get(
    "/library",
    summary="List agricultural knowledge library with rich metadata filters",
    description="Returns public agricultural manuals with category, crop, topic, language, publisher, and text filters.",
)
async def get_document_library(
    category: Optional[str] = Query(None),
    crop: Optional[str] = Query(None),
    topic: Optional[str] = Query(None),
    language: Optional[str] = Query(None),
    publisher: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    processing_status: Optional[str] = Query(None),
    current_user: Optional[User] = Depends(get_optional_current_user),
    db: AsyncSession = Depends(get_db),
):
    query = select(Document)
    if not current_user or current_user.role != "admin":
        if current_user:
            query = query.where(or_(Document.is_public == True, Document.uploaded_by == current_user.id))
        else:
            query = query.where(Document.is_public == True)

    if processing_status:
        query = query.where(Document.processing_status == processing_status)

    query = query.order_by(Document.id.desc())
    docs = (await db.execute(query)).scalars().all()

    items = []
    for doc in docs:
        total_chunks = (await db.execute(
            select(func.count(DocumentChunk.id)).where(DocumentChunk.document_id == doc.id)
        )).scalar_one() or 0
        item = _format_library_item(doc, total_chunks)

        if category and category.lower() != "all" and category.lower() not in item["category"].lower():
            continue
        if crop and crop.lower() != "all" and crop.lower() not in item["crop"].lower():
            continue
        if topic and topic.lower() != "all" and topic.lower() not in item["topic"].lower():
            continue
        if language and language.lower() != "all" and language.lower() not in item["language"].lower():
            continue
        if publisher and publisher.lower() != "all" and publisher.lower() not in item["publisher"].lower():
            continue
        if search and search.strip():
            s = search.strip().lower()
            haystack = f"{item['document_name']} {item['title']} {item['category']} {item['crop']} {item['topic']} {item['publisher']}".lower()
            if s not in haystack:
                continue

        items.append(item)

    return {"documents": items, "total": len(items)}


@router.get(
    "/{document_id}/preview",
    summary="Preview indexed chunks and metadata for a knowledge base document",
)
async def preview_document_chunks(
    document_id: int,
    current_user: Optional[User] = Depends(get_optional_current_user),
    db: AsyncSession = Depends(get_db),
):
    doc = await db.get(Document, document_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found.")
    if not doc.is_public and (not current_user or (doc.uploaded_by != current_user.id and current_user.role != "admin")):
        raise HTTPException(status_code=403, detail="Access denied for private document.")

    chunks = (await db.execute(
        select(DocumentChunk).where(DocumentChunk.document_id == doc.id).order_by(DocumentChunk.page_number, DocumentChunk.chunk_index)
    )).scalars().all()

    item = _format_library_item(doc, len(chunks))
    return {
        "document": item,
        "has_pdf_file": bool(doc.file_path and os.path.exists(doc.file_path) and doc.file_path.lower().endswith(".pdf")),
        "chunks": [
            {
                "id": c.id,
                "page_number": c.page_number,
                "chunk_index": c.chunk_index,
                "text": c.chunk_text,
            }
            for c in chunks
        ],
    }


@router.get(
    "/{document_id}/file",
    summary="Download or stream original PDF file if present on disk",
)
async def download_document_file(
    document_id: int,
    current_user: Optional[User] = Depends(get_optional_current_user),
    db: AsyncSession = Depends(get_db),
):
    doc = await db.get(Document, document_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found.")
    if not doc.is_public and (not current_user or (doc.uploaded_by != current_user.id and current_user.role != "admin")):
        raise HTTPException(status_code=403, detail="Access denied.")
    if not doc.file_path or not os.path.exists(doc.file_path):
        raise HTTPException(status_code=404, detail="Physical file not stored for this seed record; use /preview to inspect indexed chunks.")
    return FileResponse(path=doc.file_path, filename=doc.document_name, media_type="application/pdf")


@router.get(
    "",
    response_model=List[DocumentResponse],
    summary="List accessible agricultural documents",
    description="Returns public documents and user-owned private documents with optional metadata filtering.",
)
async def list_documents(
    processing_status: Optional[str] = Query(None, description="Filter by status: pending, processing, completed, failed"),
    category: Optional[str] = Query(None),
    crop: Optional[str] = Query(None),
    topic: Optional[str] = Query(None),
    language: Optional[str] = Query(None),
    publisher: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    query = select(Document)

    # Role-based visibility:
    # Admins see all documents; farmers and experts see public docs + their own uploads
    if current_user.role != "admin":
        query = query.where(
            or_(
                Document.is_public == True,
                Document.uploaded_by == current_user.id,
            )
        )

    if processing_status:
        query = query.where(Document.processing_status == processing_status)

    query = query.order_by(Document.id.desc())
    result = await db.execute(query)
    docs = result.scalars().all()

    # Annotate total chunks and filter by metadata
    response_list = []
    for doc in docs:
        meta = doc.meta_info if isinstance(doc.meta_info, dict) else {}
        if category and category.lower() not in str(meta.get("category", "")).lower():
            continue
        if crop and crop.lower() not in str(meta.get("crop", "")).lower():
            continue
        if topic and topic.lower() not in str(meta.get("topic", "")).lower():
            continue
        if language and language.lower() not in str(meta.get("language", "")).lower():
            continue
        if publisher and publisher.lower() not in str(meta.get("publisher", "")).lower():
            continue
        if search and search.strip():
            s = search.strip().lower()
            hay = f"{doc.document_name} {meta.get('title', '')} {meta.get('category', '')} {meta.get('crop', '')} {meta.get('publisher', '')}".lower()
            if s not in hay:
                continue

        chunk_count_result = await db.execute(
            select(func.count(DocumentChunk.id)).where(DocumentChunk.document_id == doc.id)
        )
        total_chunks = chunk_count_result.scalar_one() or 0
        doc_res = DocumentResponse.model_validate(doc)
        doc_res.total_chunks = total_chunks
        response_list.append(doc_res)

    return response_list[skip : skip + limit]


@router.get(
    "/{document_id}",
    response_model=DocumentResponse,
    summary="Get document details by ID",
)
async def get_document(
    document_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    doc = await db.get(Document, document_id)
    if not doc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found.",
        )

    # Verify visibility: public or owned by user or admin
    if not doc.is_public and doc.uploaded_by != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: you do not have permission to view this private document.",
        )

    chunk_count_result = await db.execute(
        select(func.count(DocumentChunk.id)).where(DocumentChunk.document_id == doc.id)
    )
    total_chunks = chunk_count_result.scalar_one() or 0
    res = DocumentResponse.model_validate(doc)
    res.total_chunks = total_chunks
    return res


@router.delete(
    "/{document_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete a document and its vector embeddings",
)
async def delete_document(
    document_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    doc = await db.get(Document, document_id)
    if not doc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found.",
        )

    # Authorization: only admin or the user who uploaded can delete
    if current_user.role != "admin" and doc.uploaded_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: you do not have permission to delete this document.",
        )

    # 1. Delete vectors from Qdrant
    vector_store.delete_document_vectors(doc.id)

    # 2. Delete physical file from disk if exists
    try:
        if doc.file_path and os.path.exists(doc.file_path):
            os.remove(doc.file_path)
    except Exception as e:
        logger.warning(f"Could not delete file {doc.file_path}: {e}")

    # 3. Delete from MySQL (cascades to document_chunks)
    await db.delete(doc)
    await db.commit()

    logger.info(f"User {current_user.email} deleted document ID {document_id}")
    return {
        "success": True,
        "message": f"Document '{doc.document_name}' and its vector embeddings deleted successfully.",
        "document_id": document_id,
    }


@router.post(
    "/{document_id}/process",
    response_model=DocumentProcessResponse,
    summary="Trigger or retry document ingestion in background",
)
async def process_document_endpoint(
    document_id: int,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    doc = await db.get(Document, document_id)
    if not doc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found.",
        )

    # Authorization: admin or document owner
    if current_user.role != "admin" and doc.uploaded_by != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: you do not have permission to trigger processing on this document.",
        )

    # Queue background task
    background_tasks.add_task(ingest_document, doc.id)

    return DocumentProcessResponse(
        document_id=doc.id,
        processing_status="processing",
        message="Document processing queued in background.",
    )

