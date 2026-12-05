import json
import logging
import re
import sys
from pathlib import Path

logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
logging.getLogger("sqlalchemy.engine.Engine").setLevel(logging.WARNING)

BACKEND_DIR = Path(__file__).resolve().parent
ROOT_DIR = BACKEND_DIR.parent
sys.path.insert(0, str(BACKEND_DIR))

from fastapi.testclient import TestClient
from app.main import app
from app.services import security_service
from app.services.gemini_service import gemini_service
from app.services.vector_store import vector_store
from app.services.embeddings import EmbeddingService

TELUGU_RE = re.compile(r"[\u0C00-\u0C7F]")
HINDI_RE = re.compile(r"[\u0900-\u097F]")

PHASE16_SIX_QUESTIONS = [
    ("Paddy Fertilizer", "What is the best fertilizer schedule for paddy using Urea, DAP, and MOP?", "English"),
    ("Cotton Pest", "How can I identify and control pink bollworm and whitefly in cotton?", "English"),
    ("Chilli Disease", "How do I manage leaf curl virus and thrips in chilli crops?", "English"),
    ("Groundnut Irrigation", "What are the critical irrigation stages for groundnut cultivation?", "English"),
    ("Soil Management", "How should farmers improve soil organic carbon and test soil pH?", "English"),
    ("Government Schemes", "What are PM-KISAN and PMFBY schemes and their farmer benefits?", "English"),
]

MULTILINGUAL_GEMINI_TESTS = [
    ("Telugu Paddy Fertilizer", "వరి పంటకు యూరియా, డీఏపీ మరియు ఎంఓపీ ఎరువుల మోతాదు ఎంత?", "Telugu"),
    ("Hindi Wheat Irrigation", "गेहूं की फसल में पहली CRI सिंचाई कब और क्यों करनी चाहिए?", "Hindi"),
]


def run_phase16_suite():
    # 1. Verify .gitignore & .env.example safety hygiene
    gitignore_text = (ROOT_DIR / ".gitignore").read_text(encoding="utf-8")
    assert "backend/.env" in gitignore_text and "*.env" in gitignore_text, "backend/.env must be in .gitignore"

    env_example = (BACKEND_DIR / ".env.example").read_text(encoding="utf-8")
    assert "GEMINI_API_KEY=your_gemini_api_key_here" in env_example, ".env.example must keep placeholder key"
    assert "AQ." not in env_example, "Real key must never appear in .env.example"

    frontend_src = (ROOT_DIR / "src" / "App.jsx").read_text(encoding="utf-8")
    assert "AQ.Ab8" not in frontend_src, "API key must never be exposed in frontend code!"

    metrics = {
        "env_hygiene_passed": True,
        "system_status": {},
        "gemini_6_questions": [],
        "gemini_multilingual": [],
        "fallback_test": {},
        "qdrant_test": {},
        "weather_and_irrigation_tests": [],
    }

    with TestClient(app) as client:
        # 2. Probe live system status
        sr = client.get("/api/system/status", params={"probe": "true", "location": "Hyderabad"})
        assert sr.status_code == 200, f"/api/system/status failed: {sr.text}"
        sys_data = sr.json()
        metrics["system_status"] = sys_data
        print("SYSTEM STATUS:", json.dumps(sys_data, indent=2))

        assert sys_data["gemini"]["key_configured"] is True
        assert sys_data["gemini"]["connected"] is True, f"Expected live Gemini connectivity! Got: {sys_data['gemini']}"
        assert sys_data["qdrant"]["status"] == "active" and sys_data["qdrant"]["vector_count"] > 0
        assert sys_data["bm25_hybrid"]["status"] == "active"
        assert sys_data["weather"]["connected"] is True, f"Expected live Open-Meteo Weather! Got: {sys_data['weather']}"

        # 3. Direct Qdrant vector query check
        q_vec = EmbeddingService.embed_text("Best NPK fertilizer schedule for paddy rice")
        q_hits = vector_store.search_chunks(query_vector=q_vec, limit=4, score_threshold=0.20)
        assert len(q_hits) >= 2, f"Expected Qdrant semantic hits, got {len(q_hits)}"
        metrics["qdrant_test"] = {
            "mode": vector_store.backend_mode,
            "collection": vector_store.collection_name,
            "vector_count": vector_store.get_collection_count(),
            "sample_hits_count": len(q_hits),
            "top_hit_doc": q_hits[0].get("document_name"),
            "top_hit_score": round(float(q_hits[0].get("score", 0.0)), 4),
        }

        # 4. Run 6 required Gemini API connectivity & distinctiveness tests
        en_answers = []
        for label, q_text, lang in PHASE16_SIX_QUESTIONS:
            security_service._request_timestamps.clear()
            r = client.post("/api/assistant/query", json={"question": q_text, "language": lang})
            assert r.status_code == 200, f"{label} failed: {r.text}"
            body = r.json()
            ans = (body.get("answer") or "").strip()
            assert body.get("context_found") is True
            assert body.get("generation_mode") == "gemini_llm", f"{label} fell back unexpectedly: {body.get('generation_mode')}"
            assert len(body.get("sources") or []) >= 1
            assert len(ans) > 80

            en_answers.append(ans)
            metrics["gemini_6_questions"].append({
                "label": label,
                "question": q_text,
                "generation_mode": body.get("generation_mode"),
                "llm_model": body.get("llm_model"),
                "sources": body.get("sources"),
                "followups": body.get("followups"),
                "answer_length": len(ans),
                "answer_preview": ans[:220],
            })

        # Ensure all 6 answers are meaningfully distinct
        prefixes = {a[:120].lower() for a in en_answers}
        assert len(prefixes) == 6, "Expected 6 distinct Gemini answers!"

        # 5. Run Multilingual Telugu & Hindi Gemini RAG checks
        for label, q_text, lang in MULTILINGUAL_GEMINI_TESTS:
            security_service._request_timestamps.clear()
            r = client.post("/api/assistant/query", json={"question": q_text, "language": lang})
            assert r.status_code == 200
            body = r.json()
            ans = (body.get("answer") or "").strip()
            assert body.get("generation_mode") == "gemini_llm", f"{label} expected gemini_llm, got {body.get('generation_mode')}"
            assert len(body.get("sources") or []) >= 1
            if lang == "Telugu":
                assert TELUGU_RE.search(ans), f"Expected Telugu script in response: {ans[:120]}"
            if lang == "Hindi":
                assert HINDI_RE.search(ans), f"Expected Devanagari script in response: {ans[:120]}"

            metrics["gemini_multilingual"].append({
                "label": label,
                "language": lang,
                "generation_mode": body.get("generation_mode"),
                "llm_model": body.get("llm_model"),
                "sources": body.get("sources"),
                "answer_preview": ans[:220],
            })

        # 6. Verify Graceful Fallback when Gemini is temporarily unavailable
        saved_client = gemini_service.client
        saved_status = gemini_service.last_status
        saved_model = gemini_service.active_model
        try:
            gemini_service.client = None
            gemini_service.last_status = "fallback"
            gemini_service.active_model = None

            security_service._request_timestamps.clear()
            rf = client.post("/api/assistant/query", json={
                "question": "How to manage stem borer in paddy?",
                "language": "English",
            })
            assert rf.status_code == 200
            fb_body = rf.json()
            assert fb_body.get("generation_mode") == "grounded_rag_synthesis"
            assert fb_body.get("llm_model") == "ICAR-RAG-Grounded-Synthesis"
            assert len(fb_body.get("sources") or []) >= 1

            sf = client.get("/api/system/status")
            assert sf.status_code == 200
            sf_data = sf.json()
            assert sf_data["gemini"]["connected"] is False

            metrics["fallback_test"] = {
                "passed": True,
                "generation_mode": fb_body.get("generation_mode"),
                "llm_model": fb_body.get("llm_model"),
                "sources_preserved": len(fb_body.get("sources") or []),
                "honest_status_connected": sf_data["gemini"]["connected"],
            }
        finally:
            gemini_service.client = saved_client
            gemini_service.last_status = saved_status
            gemini_service.active_model = saved_model

        # 7. Verify Live Weather API & Weather-Based Irrigation Intelligence
        for loc, crop, method in [
            ("Hyderabad", "Groundnut", "Drip Irrigation"),
            ("Warangal", "Cotton", "Sprinkler"),
            ("Guntur", "Chilli", "Drip Irrigation"),
        ]:
            wr = client.get("/api/farm/weather", params={"location": loc})
            assert wr.status_code == 200
            wdata = wr.json()
            assert wdata.get("live_weather_connected") is True
            assert wdata.get("weather_source") == "open_meteo_live"

            ir = client.post("/api/irrigation/schedule", json={
                "crop": crop,
                "farm_location": loc,
                "irrigation_method": method,
                "soil_type": "Red Loamy",
                "cultivation_area": 2.0,
                "language": "English",
            })
            assert ir.status_code == 200
            idata = ir.json()
            assert idata.get("live_weather_connected") is True
            assert idata.get("weather_source") == "open_meteo_live"
            assert idata.get("et0_mm_day") is not None

            metrics["weather_and_irrigation_tests"].append({
                "location": loc,
                "crop": crop,
                "temperature": wdata.get("temperature"),
                "condition": wdata.get("condition"),
                "rainfall_forecast_3d": wdata.get("rainfall_forecast_3d"),
                "et0_mm_day": wdata.get("et0_mm_day"),
                "irrigation_weather_source": idata.get("weather_source"),
                "daily_water_need": idata.get("daily_water_need"),
                "weather_note": idata.get("weather_note"),
            })

    out_path = Path(
        r"C:\Users\chait\.gemini\antigravity\brain\5bb16a31-2b97-4529-b85c-566e06b39250\scratch\phase16_activation_metrics.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    print("PHASE 16 INFRASTRUCTURE & CONNECTIVITY SUITE: ALL PASSED!")


if __name__ == "__main__":
    run_phase16_suite()
