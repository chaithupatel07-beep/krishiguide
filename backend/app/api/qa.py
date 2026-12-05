import re
from typing import Optional, List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.database.connection import get_db
from app.models.agricultural_qa import AgriculturalQA, QAFollowup, QADocumentMapping
from app.models.document import Document

router = APIRouter(prefix="/api/qa", tags=["Agricultural Q&A Knowledge Bank"])


def _lang_suffix(language: str) -> str:
    low = (language or "English").strip().lower()
    if "telugu" in low or low == "te":
        return "te"
    if "hindi" in low or low == "hi":
        return "hi"
    return "en"


def _serialize_qa(item: AgriculturalQA, suffix: str = "en") -> Dict[str, Any]:
    doc_name = item.source_document.document_name if item.source_document else None
    followups_localized = [
        getattr(f, f"followup_{suffix}", f.followup_en)
        for f in (item.followups or [])
    ]
    return {
        "id": item.id,
        "question_id": item.question_id,
        "crop": item.crop,
        "category": item.category,
        "topic": item.topic,
        "question": getattr(item, f"question_{suffix}", item.question_en),
        "answer": getattr(item, f"answer_{suffix}", item.answer_en),
        "question_en": item.question_en,
        "answer_en": item.answer_en,
        "question_te": item.question_te,
        "answer_te": item.answer_te,
        "question_hi": item.question_hi,
        "answer_hi": item.answer_hi,
        "source_document_id": item.source_document_id,
        "source_document_name": doc_name,
        "source_page": item.source_page,
        "source_publisher": item.source_publisher,
        "keywords": item.keywords or [],
        "verification_status": item.verification_status,
        "followups": followups_localized,
        "followups_multilingual": [
            {
                "en": f.followup_en,
                "te": f.followup_te,
                "hi": f.followup_hi,
            }
            for f in (item.followups or [])
        ],
        "mapped_documents": [
            {
                "document_id": m.document_id,
                "document_name": m.document.document_name if m.document else None,
                "relevance_score": m.relevance_score,
            }
            for m in (item.document_mappings or [])
        ],
    }


async def find_contextual_followups(
    db: AsyncSession,
    question: str,
    crop: Optional[str],
    intent: Optional[str],
    language: str = "English",
    context_found: bool = True,
) -> Dict[str, Any]:
    """
    Matches relevant follow-up questions and optional verified reference metadata
    from the Agricultural Q&A Knowledge Bank without replacing live RAG generation.
    """
    if not context_found:
        return {"followups": [], "matched_qa_id": None, "reference_answer": None}

    suffix = _lang_suffix(language)
    q_low = (question or "").strip().lower()
    crop_norm = (crop or "").strip().lower()
    if crop_norm == "rice":
        crop_aliases = ["paddy", "rice"]
    else:
        crop_aliases = [crop_norm] if crop_norm else []

    intent_to_cat = {
        "fertilizer": "Fertilizer Management",
        "pest_management": "Pest Management",
        "disease_identification": "Crop Diseases",
        "irrigation": "Irrigation Advice",
        "soil_management": "Soil Management",
        "government_schemes": "Government Schemes",
        "organic_farming": "Organic Farming",
        "farm_economics": "Post-Harvest Management",
        "modern_agriculture": "Modern Agriculture",
        "weather_advisory": "Weather & Climate",
        "seeds_sowing": "Seeds & Sowing",
    }
    target_cat = intent_to_cat.get(intent or "")

    stmt = select(AgriculturalQA).options(selectinload(AgriculturalQA.followups))
    rows = (await db.execute(stmt)).scalars().all()
    if not rows:
        return {"followups": [], "matched_qa_id": None, "reference_answer": None}

    q_tokens = set(re.findall(r"[a-zA-Z0-9\u0900-\u097F\u0C00-\u0C7F]{2,}", q_low))
    best_row = None
    best_score = -1.0

    for r in rows:
        score = 0.0
        r_crop = (r.crop or "").lower()
        r_cat = (r.category or "").lower()
        # Exact question match check across any language
        if q_low in (r.question_en.lower(), r.question_te.lower(), r.question_hi.lower()):
            score += 10.0

        if crop_aliases and any(a == r_crop or a in r_crop for a in crop_aliases):
            score += 3.0
        if target_cat and target_cat.lower() in r_cat:
            score += 2.0

        r_text = f"{r.question_en} {r.question_te} {r.question_hi} {r.topic} {' '.join(r.keywords or [])}".lower()
        overlap = sum(1 for t in q_tokens if t in r_text)
        score += min(4.0, overlap * 0.6)

        if score > best_score:
            best_score = score
            best_row = r

    if not best_row or best_score < 1.5:
        return {"followups": [], "matched_qa_id": None, "reference_answer": None}

    followups = [
        getattr(f, f"followup_{suffix}", f.followup_en)
        for f in (best_row.followups or [])[:3]
    ]
    ref_ans = getattr(best_row, f"answer_{suffix}", best_row.answer_en)
    return {
        "followups": followups,
        "matched_qa_id": best_row.question_id if best_score >= 3.5 else None,
        "reference_answer": ref_ans if best_score >= 8.0 else None,
    }


@router.get("/bank", summary="Search and filter the 315+ trilingual Agricultural Q&A Knowledge Bank")
async def list_qa_bank(
    crop: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    topic: Optional[str] = Query(None),
    language: str = Query("English"),
    verification_status: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    limit: int = Query(30, ge=1, le=400),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_db),
):
    suffix = _lang_suffix(language)
    stmt = (
        select(AgriculturalQA)
        .options(
            selectinload(AgriculturalQA.source_document),
            selectinload(AgriculturalQA.followups),
            selectinload(AgriculturalQA.document_mappings).selectinload(QADocumentMapping.document),
        )
        .order_by(AgriculturalQA.id.asc())
    )
    all_rows = (await db.execute(stmt)).scalars().all()

    crop_counts: Dict[str, int] = {}
    category_counts: Dict[str, int] = {}
    verified_total = 0

    for row in all_rows:
        crop_counts[row.crop] = crop_counts.get(row.crop, 0) + 1
        category_counts[row.category] = category_counts.get(row.category, 0) + 1
        if row.verification_status == "verified":
            verified_total += 1

    filtered = []
    search_low = (search or "").strip().lower()
    for row in all_rows:
        if crop and crop.lower() != "all" and row.crop.lower() != crop.lower():
            continue
        if category and category.lower() != "all" and row.category.lower() != category.lower():
            continue
        if topic and topic.lower() != "all" and topic.lower() not in row.topic.lower():
            continue
        if verification_status and verification_status.lower() != "all" and row.verification_status.lower() != verification_status.lower():
            continue
        if search_low:
            haystack = (
                f"{row.question_id} {row.crop} {row.category} {row.topic} "
                f"{row.question_en} {row.question_te} {row.question_hi} "
                f"{row.answer_en} {' '.join(row.keywords or [])}"
            ).lower()
            if search_low not in haystack:
                continue
        filtered.append(row)

    sliced = filtered[offset : offset + limit]
    return {
        "bank_total": len(all_rows),
        "verified_count": verified_total,
        "total": len(filtered),
        "language": language,
        "crops": sorted(crop_counts.items(), key=lambda x: x[0]),
        "categories": sorted(category_counts.items(), key=lambda x: x[0]),
        "items": [_serialize_qa(item, suffix=suffix) for item in sliced],
    }


@router.get("/suggestions", summary="Get quick suggested Q&A prompts by crop/language")
async def get_qa_suggestions(
    crop: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    language: str = Query("English"),
    limit: int = Query(8, ge=1, le=25),
    db: AsyncSession = Depends(get_db),
):
    suffix = _lang_suffix(language)
    stmt = (
        select(AgriculturalQA)
        .options(
            selectinload(AgriculturalQA.source_document),
            selectinload(AgriculturalQA.followups),
            selectinload(AgriculturalQA.document_mappings).selectinload(QADocumentMapping.document),
        )
        .where(AgriculturalQA.verification_status == "verified")
        .order_by(AgriculturalQA.id.asc())
    )
    rows = (await db.execute(stmt)).scalars().all()
    out = []
    for row in rows:
        if crop and crop.lower() != "all" and row.crop.lower() != crop.lower():
            continue
        if category and category.lower() != "all" and row.category.lower() != category.lower():
            continue
        out.append(_serialize_qa(row, suffix=suffix))
        if len(out) >= limit:
            break
    return {"total": len(out), "language": language, "suggestions": out}


@router.get("/bank/{question_id}", summary="Get complete trilingual Q&A record and document mappings")
async def get_qa_detail(
    question_id: str,
    language: str = Query("English"),
    db: AsyncSession = Depends(get_db),
):
    suffix = _lang_suffix(language)
    stmt = (
        select(AgriculturalQA)
        .options(
            selectinload(AgriculturalQA.source_document),
            selectinload(AgriculturalQA.followups),
            selectinload(AgriculturalQA.document_mappings).selectinload(QADocumentMapping.document),
        )
        .where(AgriculturalQA.question_id == question_id)
    )
    row = (await db.execute(stmt)).scalars().first()
    if not row:
        raise HTTPException(status_code=404, detail=f"Q&A record '{question_id}' not found.")
    return _serialize_qa(row, suffix=suffix)
