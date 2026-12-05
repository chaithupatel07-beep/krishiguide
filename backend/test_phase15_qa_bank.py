import json
import logging
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
logging.getLogger("sqlalchemy.engine.Engine").setLevel(logging.WARNING)

BACKEND_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BACKEND_DIR))

from fastapi.testclient import TestClient
from app.main import app
from app.services import security_service

TELUGU_RE = re.compile(r"[\u0C00-\u0C7F]")
HINDI_RE = re.compile(r"[\u0900-\u097F]")

EXPECTED_CROPS = [
    "Paddy",
    "Cotton",
    "Chilli",
    "Tomato",
    "Maize",
    "Groundnut",
    "Redgram",
    "Wheat",
    "Soybean",
    "Sugarcane",
    "Mango",
]

# Sampled Knowledge Bank queries across EN, TE, HI
KB_LIVE_RAG_SAMPLES = [
    # English samples (16)
    ("PADDY_001", "English"),
    ("COTTON_001", "English"),
    ("CHILLI_001", "English"),
    ("TOMATO_001", "English"),
    ("MAIZE_001", "English"),
    ("GROUNDNUT_001", "English"),
    ("REDGRAM_001", "English"),
    ("WHEAT_001", "English"),
    ("SOYBEAN_001", "English"),
    ("SUGARCANE_001", "English"),
    ("MANGO_001", "English"),
    ("SOIL_001", "English"),
    ("FERT_001", "English"),
    ("IRRIG_001", "English"),
    ("SCHEME_001", "English"),
    ("POSTHARV_001", "English"),
    # Telugu samples (8)
    ("PADDY_002", "Telugu"),
    ("COTTON_002", "Telugu"),
    ("CHILLI_002", "Telugu"),
    ("TOMATO_002", "Telugu"),
    ("IRRIG_002", "Telugu"),
    ("FERT_002", "Telugu"),
    ("SCHEME_002", "Telugu"),
    ("ORGANIC_001", "Telugu"),
    # Hindi samples (8)
    ("PADDY_003", "Hindi"),
    ("WHEAT_002", "Hindi"),
    ("SOYBEAN_002", "Hindi"),
    ("SUGARCANE_002", "Hindi"),
    ("SOIL_002", "Hindi"),
    ("IRRIG_003", "Hindi"),
    ("SCHEME_003", "Hindi"),
    ("MODERN_001", "Hindi"),
]

# Completely new agricultural questions NOT verbatim in the 315 Q&A Bank
OUT_OF_BANK_QUESTIONS = [
    # English (4)
    ("What is the recommended seed rate and Rhizobium inoculation dose for summer greengram moong?", "English", ["greengram", "rhizobium", "seed", "spacing", "kg"]),
    ("How does soil solarization using transparent polythene sheet reduce nursery damping-off?", "English", ["solarization", "nursery", "soil", "fung", "trichoderma", "temperature"]),
    ("When should potassium nitrate 13-0-45 foliar spray be applied during cotton boll development?", "English", ["cotton", "boll", "potassium", "foliar", "spray", "nutrient"]),
    ("What moisture percentage should paddy grain reach before safe hermetically sealed storage?", "English", ["moisture", "paddy", "12", "14", "storage", "grain"]),
    # Telugu (4)
    ("వరి నారుమడిలో జింక్ లోపం రాకుండా ఏ జాగ్రత్తలు తీసుకోవాలి?", "Telugu", []),
    ("పత్తి పంటలో గులాబీ రంగు పురుగు నివారణకు లింగాకర్షక బుట్టలు ఎన్ని పెట్టాలి?", "Telugu", []),
    ("నేల ఆరోగ్య కార్డు ద్వారా రైతులకు కలిగే ఉపయోగాలు ఏమిటి?", "Telugu", []),
    ("టమోటా పంటలో ఆకు ముడత వైరస్ వ్యాప్తి చెందకుండా తెల్లదోమను ఎలా నియంత్రించాలి?", "Telugu", []),
    # Hindi (4)
    ("गेहूं में पहली सिंचाई किस अवस्था पर करनी चाहिए और क्यों?", "Hindi", []),
    ("सोयाबीन की फसल में पीला मोजेक रोग की रोकथाम कैसे करें?", "Hindi", []),
    ("ड्रिप सिंचाई से गन्ने की फसल में जल और उर्वरक की कितनी बचत होती है?", "Hindi", []),
    ("प्रधानमंत्री फसल बीमा योजना के तहत प्राकृतिक आपदा की सूचना कितने घंटे में देनी होती है?", "Hindi", []),
]

OUT_OF_DOMAIN_QUESTIONS = [
    ("Explain quantum entanglement and topological qubits in superconducting processors.", "English"),
    ("Who won the FIFA World Cup golden boot in 2014 and what were the match scores?", "English"),
]


def run_tests():
    db_path = BACKEND_DIR / "agriai.db"
    conn = sqlite3.connect(str(db_path))
    cur = conn.cursor()

    # Check direct DB counts and page existence
    valid_doc_pages = set(
        cur.execute("SELECT document_id, page_number FROM document_chunks").fetchall()
    )
    valid_docs = {
        row[0]: row[1]
        for row in cur.execute("SELECT id, document_name FROM documents").fetchall()
    }
    conn.close()

    with TestClient(app) as client:
        # 1. Fetch entire Q&A Bank via API
        res = client.get("/api/qa/bank", params={"limit": 400, "language": "English"})
        assert res.status_code == 200, f"/api/qa/bank failed: {res.text}"
        bank_data = res.json()
        items = bank_data["items"]

        assert bank_data["bank_total"] >= 300, f"Expected >=300 Q&As, got {bank_data['bank_total']}"
        assert len(items) == bank_data["bank_total"], "Limit=400 did not return full Q&A dataset"

        seen_qids = set()
        seen_en_q = set()
        crop_counts = Counter()
        category_counts = Counter()
        verif_counts = Counter()
        doc_usage = Counter()
        followup_total = 0
        invalid_citations = []
        language_failures = []
        lookup = {}

        for item in items:
            qid = item["question_id"]
            lookup[qid] = item
            assert qid not in seen_qids, f"Duplicate question_id: {qid}"
            seen_qids.add(qid)

            q_en = (item["question_en"] or "").strip()
            a_en = (item["answer_en"] or "").strip()
            q_te = (item["question_te"] or "").strip()
            a_te = (item["answer_te"] or "").strip()
            q_hi = (item["question_hi"] or "").strip()
            a_hi = (item["answer_hi"] or "").strip()

            assert q_en and a_en, f"{qid}: empty English Q/A"
            assert q_te and a_te, f"{qid}: empty Telugu Q/A"
            assert q_hi and a_hi, f"{qid}: empty Hindi Q/A"

            q_en_low = q_en.lower()
            assert q_en_low not in seen_en_q, f"Duplicate English question text: {qid} -> {q_en}"
            seen_en_q.add(q_en_low)

            if not (TELUGU_RE.search(q_te) and TELUGU_RE.search(a_te)):
                language_failures.append(f"{qid}: missing Telugu Unicode script")
            if not (HINDI_RE.search(q_hi) and HINDI_RE.search(a_hi)):
                language_failures.append(f"{qid}: missing Devanagari Unicode script")

            # Follow-ups
            fups = item.get("followups_multilingual", [])
            assert len(fups) >= 3, f"{qid}: expected >=3 followups, got {len(fups)}"
            for idx, f in enumerate(fups):
                if not f.get("en") or not TELUGU_RE.search(f.get("te", "")) or not HINDI_RE.search(f.get("hi", "")):
                    language_failures.append(f"{qid} followup#{idx}: invalid trilingual text")
                followup_total += 1

            # Citation verification against actual SQLite documents + document_chunks
            doc_id = item.get("source_document_id")
            src_page = item.get("source_page")
            src_pub = (item.get("source_publisher") or "").strip()
            if doc_id not in valid_docs or not src_page or (doc_id, src_page) not in valid_doc_pages or not src_pub:
                invalid_citations.append((qid, doc_id, src_page, src_pub))

            crop_counts[item["crop"]] += 1
            category_counts[item["category"]] += 1
            verif_counts[item["verification_status"]] += 1
            doc_usage[item.get("source_document_name") or f"doc#{doc_id}"] += 1

        assert not language_failures, f"Language script failures: {language_failures[:10]}"
        assert not invalid_citations, f"Invalid/ungrounded PDF citations found: {invalid_citations[:10]}"
        assert followup_total >= 900, f"Expected >=900 followups across EN/TE/HI entries, got {followup_total * 3}"

        for crop_name in EXPECTED_CROPS:
            assert crop_counts[crop_name] >= 15, f"Crop '{crop_name}' has {crop_counts[crop_name]} < 15 Q&As"

        # 2. Check API filter & localization endpoints
        r_te = client.get("/api/qa/bank", params={"crop": "Paddy", "language": "Telugu", "limit": 20})
        assert r_te.status_code == 200
        te_data = r_te.json()
        assert te_data["total"] >= 15
        assert TELUGU_RE.search(te_data["items"][0]["question"])
        assert TELUGU_RE.search(te_data["items"][0]["answer"])

        r_hi = client.get("/api/qa/bank", params={"category": "Irrigation Advice", "language": "Hindi", "limit": 20})
        assert r_hi.status_code == 200
        hi_data = r_hi.json()
        assert hi_data["total"] >= 15
        assert HINDI_RE.search(hi_data["items"][0]["question"])

        r_det = client.get("/api/qa/bank/PADDY_001", params={"language": "Telugu"})
        assert r_det.status_code == 200
        det = r_det.json()
        assert det["question_id"] == "PADDY_001"
        assert len(det["followups"]) >= 3
        assert TELUGU_RE.search(det["followups"][0])

        r_404 = client.get("/api/qa/bank/NON_EXISTENT_999")
        assert r_404.status_code == 404

        r_sug = client.get("/api/qa/suggestions", params={"crop": "Cotton", "language": "Hindi", "limit": 6})
        assert r_sug.status_code == 200
        assert len(r_sug.json()["suggestions"]) >= 5

        # 3. Live RAG integration tests across sampled KB entries in EN, TE, HI
        kb_rag_results = []
        lang_stats = defaultdict(lambda: {"passed": 0, "total": 0})
        english_answers = []

        for qid, lang in KB_LIVE_RAG_SAMPLES:
            security_service._request_timestamps.clear()
            item = lookup[qid]
            if lang == "English":
                q_text = item["question_en"]
            elif lang == "Telugu":
                q_text = item["question_te"]
            else:
                q_text = item["question_hi"]

            r = client.post("/api/assistant/query", json={"question": q_text, "language": lang})
            assert r.status_code == 200, f"{qid} ({lang}) HTTP {r.status_code}: {r.text}"
            body = r.json()

            lang_stats[lang]["total"] += 1
            ans = (body.get("answer") or "").strip()
            sources = body.get("sources") or []
            fups = body.get("followups") or []

            ok_lang = True
            if lang == "Telugu" and not TELUGU_RE.search(ans):
                ok_lang = False
            if lang == "Hindi" and not HINDI_RE.search(ans):
                ok_lang = False

            passed = bool(ans and body.get("context_found") and len(sources) >= 1 and len(fups) >= 1 and ok_lang)
            if passed:
                lang_stats[lang]["passed"] += 1
            if lang == "English":
                english_answers.append((qid, ans))

            kb_rag_results.append({
                "question_id": qid,
                "language": lang,
                "question": q_text,
                "context_found": body.get("context_found"),
                "generation_mode": body.get("generation_mode"),
                "matched_qa_id": body.get("matched_qa_id"),
                "sources_count": len(sources),
                "followups_count": len(fups),
                "passed": passed,
                "answer_preview": ans[:180],
            })

        # Pairwise uniqueness check across English live RAG answers
        unique_en_prefixes = {a[:160].lower() for _, a in english_answers}
        assert len(unique_en_prefixes) == len(english_answers), "Duplicate English RAG prefixes detected across distinct topics!"

        # 4. Out-of-Bank dynamic questions across EN, TE, HI
        out_of_bank_results = []
        for q_text, lang, expected_kw in OUT_OF_BANK_QUESTIONS:
            security_service._request_timestamps.clear()
            r = client.post("/api/assistant/query", json={"question": q_text, "language": lang})
            assert r.status_code == 200
            body = r.json()
            ans = (body.get("answer") or "").strip()
            sources = body.get("sources") or []

            ok_lang = True
            if lang == "Telugu":
                ok_lang = bool(TELUGU_RE.search(ans))
            elif lang == "Hindi":
                ok_lang = bool(HINDI_RE.search(ans))

            kw_hit = True if not expected_kw else any(k.lower() in ans.lower() for k in expected_kw)
            passed = bool(ans and body.get("context_found") and len(sources) >= 1 and ok_lang and kw_hit)
            lang_stats[lang]["total"] += 1
            if passed:
                lang_stats[lang]["passed"] += 1

            out_of_bank_results.append({
                "language": lang,
                "question": q_text,
                "context_found": body.get("context_found"),
                "generation_mode": body.get("generation_mode"),
                "sources": sources[:2],
                "followups": body.get("followups", []),
                "passed": passed,
                "answer_preview": ans[:180],
            })

        # 5. Out-of-domain honesty guardrail check
        guardrail_results = []
        for q_text, lang in OUT_OF_DOMAIN_QUESTIONS:
            security_service._request_timestamps.clear()
            r = client.post("/api/assistant/query", json={"question": q_text, "language": lang})
            assert r.status_code == 200
            body = r.json()
            passed = (body.get("context_found") is False) and (len(body.get("sources") or []) == 0)
            guardrail_results.append({
                "question": q_text,
                "context_found": body.get("context_found"),
                "generation_mode": body.get("generation_mode"),
                "passed": passed,
            })

    summary = {
        "total_questions": len(items),
        "total_language_pairs": len(items) * 3,
        "total_followups_unique": followup_total,
        "total_followups_language_pairs": followup_total * 3,
        "verified_count": verif_counts.get("verified", 0),
        "needs_review_count": verif_counts.get("needs_review", 0),
        "crop_counts": dict(sorted(crop_counts.items())),
        "category_counts": dict(sorted(category_counts.items())),
        "top_documents_used": doc_usage.most_common(25),
        "kb_live_rag_total": len(kb_rag_results),
        "kb_live_rag_passed": sum(1 for x in kb_rag_results if x["passed"]),
        "out_of_bank_total": len(out_of_bank_results),
        "out_of_bank_passed": sum(1 for x in out_of_bank_results if x["passed"]),
        "guardrail_total": len(guardrail_results),
        "guardrail_passed": sum(1 for x in guardrail_results if x["passed"]),
        "language_stats": dict(lang_stats),
        "kb_live_rag_results": kb_rag_results,
        "out_of_bank_results": out_of_bank_results,
        "guardrail_results": guardrail_results,
    }

    scratch_path = Path(
        r"C:\Users\chait\.gemini\antigravity\brain\5bb16a31-2b97-4529-b85c-566e06b39250\scratch\phase15_test_metrics.json"
    )
    scratch_path.parent.mkdir(parents=True, exist_ok=True)
    scratch_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    print(
        f"Phase 15 QA Bank Validation Summary:\n"
        f"  Total Unique Q&As      : {summary['total_questions']} ({summary['total_language_pairs']} EN/TE/HI pairs)\n"
        f"  Follow-ups             : {summary['total_followups_unique']} ({summary['total_followups_language_pairs']} EN/TE/HI pairs)\n"
        f"  Verification Status    : verified={summary['verified_count']}, needs_review={summary['needs_review_count']}\n"
        f"  Sampled KB Live RAG    : {summary['kb_live_rag_passed']}/{summary['kb_live_rag_total']}\n"
        f"  Out-of-Bank Live RAG   : {summary['out_of_bank_passed']}/{summary['out_of_bank_total']}\n"
        f"  Out-of-Domain Guardrail: {summary['guardrail_passed']}/{summary['guardrail_total']}\n"
        f"  Language Breakdown     : {summary['language_stats']}"
    )

    assert summary["kb_live_rag_passed"] == summary["kb_live_rag_total"], "Some KB live RAG tests failed!"
    assert summary["out_of_bank_passed"] == summary["out_of_bank_total"], "Some out-of-bank live RAG tests failed!"
    assert summary["guardrail_passed"] == summary["guardrail_total"], "Some guardrail checks failed!"


if __name__ == "__main__":
    run_tests()
