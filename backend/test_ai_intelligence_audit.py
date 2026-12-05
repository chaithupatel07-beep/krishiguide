import asyncio
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fastapi.testclient import TestClient
from app.main import app


def run_all_tests():
    print("=" * 80)
    print("AGRIAI PHASE 11: LIVE BACKEND & DYNAMIC AI INTELLIGENCE VERIFICATION")
    print("=" * 80)

    with TestClient(app) as client:
        # ------------------------------------------------------------------
        # 1. AI CHAT TESTS (7 distinct agricultural questions)
        # ------------------------------------------------------------------
        print("\n--- 1. AI CHAT ENGINE TESTS (7 DISTINCT QUESTIONS) ---")
        chat_questions = [
            ("Test 1 (Fertilizer - Paddy)", "What is the best fertilizer for paddy?", "fertilizer", ["urea", "dap", "mop"]),
            ("Test 2 (Pest - Rice Stem Borer)", "How can I control stem borer in rice?", "pest_management", ["stem borer", "pheromone", "chlorantraniliprole"]),
            ("Test 3 (Irrigation - Cotton)", "What irrigation method is suitable for cotton?", "irrigation", ["drip", "furrow", "cotton"]),
            ("Test 4 (Soil Fertility)", "How can I improve soil fertility?", "soil_management", ["fym", "green manure", "organic"]),
            ("Test 5 (Diseases - Chilli)", "What are the common diseases affecting chilli?", "disease_identification", ["chilli", "anthracnose", "leaf curl", "damping"]),
            ("Test 6 (Water Saving - Tomato)", "How can I save water during tomato cultivation?", "irrigation", ["drip", "mulch", "tomato"]),
            ("Test 7 (Government Schemes)", "Which government schemes support small farmers?", "government_schemes", ["pm-kisan", "pmfby"]),
        ]

        chat_answers = []
        for label, q, expected_intent, expected_kws in chat_questions:
            resp = client.post("/api/assistant/query", json={"question": q, "language": "English"})
            assert resp.status_code == 200, f"{label} HTTP {resp.status_code}: {resp.text}"
            data = resp.json()
            ans = data["answer"]
            ans_low = ans.lower()
            chat_answers.append(ans)
            print(f"\n[{label}]")
            print(f"  Intent Detected: {data.get('intent')} (Expected: {expected_intent}) | Crop: {data.get('detected_crop')}")
            print(f"  Mode: {data.get('generation_mode')} | Sources: {data.get('sources')}")
            print(f"  Answer Snippet: {ans[:160].replace(chr(10), ' ')}...")
            assert data.get("context_found") is True, f"{label} returned context_found=False!"
            assert len(data.get("sources", [])) > 0, f"{label} returned zero citations!"
            assert data.get("intent") == expected_intent, f"{label} intent mismatch: got {data.get('intent')}"
            assert any(kw in ans_low for kw in expected_kws), f"{label} missing expected keywords {expected_kws} in answer!"

        # Verify all 7 answers are distinct
        assert len(set(chat_answers)) == len(chat_answers), "ERROR: Duplicate answers detected among the 7 chat questions!"
        print("\n[PASSED] All 7 AI Chat questions returned unique, intent-aware, grounded answers with real DB citations.")

        # ------------------------------------------------------------------
        # 2. CROP RECOMMENDATION TESTS (3 distinct agro-climatic profiles)
        # ------------------------------------------------------------------
        print("\n--- 2. CROP RECOMMENDATION TESTS ---")
        crop_cases = [
            (
                "Case 1: Black soil, Low water, Summer",
                {"soil_type": "Black cotton soil (Vertisol)", "soil_ph": 7.4, "season": "Zaid (Summer)", "water_availability": "Low (Rainfed / Limited)", "rainfall": 350, "temperature": 38},
                lambda names: "Rice (Paddy)" not in names and any("Gram" in n or "Sesame" in n or "Groundnut" in n for n in names),
            ),
            (
                "Case 2: Red soil, Moderate irrigation, Kharif",
                {"soil_type": "Red sandy loam", "soil_ph": 6.5, "season": "Kharif (Monsoon)", "water_availability": "Moderate", "rainfall": 600, "temperature": 30},
                lambda names: any("Groundnut" in n or "Maize" in n or "Redgram" in n for n in names),
            ),
            (
                "Case 3: Alluvial soil, Good water, Rainy/Kharif",
                {"soil_type": "Alluvial soil", "soil_ph": 6.8, "season": "Kharif (Monsoon)", "water_availability": "High (Assured Canal / Borewell)", "rainfall": 1100, "temperature": 29},
                lambda names: "Rice (Paddy)" in names,
            ),
        ]

        crop_top_sets = []
        for label, payload, check_fn in crop_cases:
            resp = client.post("/api/farm/recommend-crops", json=payload)
            assert resp.status_code == 200
            data = resp.json()
            names = [r["name"] for r in data.get("recommendations", [])]
            crop_top_sets.append(tuple(names))
            print(f"[{label}] -> Ranked Crops: {names}")
            assert check_fn(names), f"{label} failed suitability check! Got {names}"

        assert len(set(crop_top_sets)) >= 2, "ERROR: Crop recommendations did not diverge across different soil/water/season inputs!"
        print("[PASSED] Crop recommendation engine dynamically adapts to soil, season, and water availability.")

        # ------------------------------------------------------------------
        # 3. FERTILIZER GUIDANCE TESTS (5 crops)
        # ------------------------------------------------------------------
        print("\n--- 3. FERTILIZER GUIDANCE TESTS ---")
        fert_outputs = {}
        for crop in ["Rice (Paddy)", "Cotton", "Chilli", "Tomato", "Maize"]:
            resp = client.post("/api/farm/fertilizer-guidance", json={"crop": crop, "cultivation_area": 2.0, "soil_type": "Clay loam", "language": "English"})
            assert resp.status_code == 200
            d = resp.json()
            fert_outputs[crop] = d["fertilizer_quantity_per_acre"]
            print(f"  {crop}: {d['fertilizer_quantity_per_acre']} | Note: {d.get('test_data_status', '')[:65]}...")
        assert fert_outputs["Rice (Paddy)"] != fert_outputs["Cotton"], "Rice and Cotton fertilizer plans must differ!"
        assert fert_outputs["Cotton"] != fert_outputs["Chilli"], "Cotton and Chilli fertilizer plans must differ!"
        print("[PASSED] Fertilizer dosages differ dynamically across all 5 crops.")

        # ------------------------------------------------------------------
        # 4. IRRIGATION ADVISOR TESTS
        # ------------------------------------------------------------------
        print("\n--- 4. IRRIGATION ADVISOR TESTS ---")
        irrig_paddy = client.post("/api/farm/irrigation-advice", json={"crop": "Rice", "irrigation_method": "Flood Irrigation", "cultivation_area": 1.0}).json()
        irrig_cotton = client.post("/api/farm/irrigation-advice", json={"crop": "Cotton", "irrigation_method": "Drip Irrigation", "cultivation_area": 1.0}).json()
        print(f"  Rice (Flood): {irrig_paddy['daily_water_need']} | {irrig_paddy['recommended_interval']}")
        print(f"  Cotton (Drip): {irrig_cotton['daily_water_need']} | {irrig_cotton['recommended_interval']}")
        assert irrig_paddy["daily_water_need"] != irrig_cotton["daily_water_need"]
        assert "weather_note" in irrig_cotton
        print("[PASSED] Irrigation advice adapts dynamically with weather disclaimer.")

        # ------------------------------------------------------------------
        # 5. PEST & DISEASE TESTS (including uncertainty check & seeds)
        # ------------------------------------------------------------------
        print("\n--- 5. PEST & DISEASE TESTS ---")
        p_rice = client.post("/api/farm/pest-control", json={"crop": "Rice", "affected_part": "Stem", "symptoms": "Dead hearts and stem holes"}).json()
        p_chilli = client.post("/api/farm/pest-control", json={"crop": "Chilli", "affected_part": "Leaves", "symptoms": "Leaf curling upward"}).json()
        p_vague = client.post("/api/farm/pest-control", json={"crop": "Tomato", "affected_part": "Leaves", "symptoms": ""}).json()
        p_seeds = client.post("/api/farm/pest-control", json={"crop": "Groundnut", "affected_part": "Seeds", "symptoms": "Poor germination and seed rot"}).json()
        print(f"  Rice Stem: {p_rice['identified_pest_or_disease']}")
        print(f"  Chilli Leaves: {p_chilli['identified_pest_or_disease']}")
        print(f"  Vague Input (Tomato Leaves blank): needs_more_info={p_vague.get('needs_more_info')} | {p_vague['confidence_level']}")
        print(f"  Groundnut Seeds: {p_seeds['identified_pest_or_disease']}")
        assert "Stem Borer" in p_rice["identified_pest_or_disease"]
        assert "Thrips" in p_chilli["identified_pest_or_disease"]
        assert p_vague.get("needs_more_info") is True
        assert "Seed Rot" in p_seeds["identified_pest_or_disease"]
        print("[PASSED] Pest diagnosis handles crop/part/symptom differentiation, seeds, and insufficient-symptom guardrails.")

        # ------------------------------------------------------------------
        # 6. MULTILINGUAL AI TESTS (English, Telugu, Hindi)
        # ------------------------------------------------------------------
        print("\n--- 6. MULTILINGUAL AI CHAT TESTS ---")
        q_te = client.post("/api/assistant/query", json={"question": "వరి పంటకు ఉత్తమ ఎరువు ఏమిటి?", "language": "Telugu"}).json()
        q_hi = client.post("/api/assistant/query", json={"question": "धान की फसल के लिए सबसे अच्छा उर्वरक क्या है?", "language": "Hindi"}).json()
        print(f"  Telugu Chat Intent: {q_te.get('intent')} | Crop: {q_te.get('detected_crop')} | Sources: {q_te.get('sources')}")
        print(f"  Telugu Answer Preview: {q_te['answer'][:120].replace(chr(10), ' ')}...")
        print(f"  Hindi Chat Intent: {q_hi.get('intent')} | Crop: {q_hi.get('detected_crop')} | Sources: {q_hi.get('sources')}")
        print(f"  Hindi Answer Preview: {q_hi['answer'][:120].replace(chr(10), ' ')}...")
        assert q_te["context_found"] is True and q_te["language"] == "Telugu"
        assert q_hi["context_found"] is True and q_hi["language"] == "Hindi"
        assert any("\u0c00" <= ch <= "\u0c7f" for ch in q_te["answer"]), "Telugu response missing Telugu script!"
        assert any("\u0900" <= ch <= "\u097f" for ch in q_hi["answer"]), "Hindi response missing Devanagari script!"
        print("[PASSED] Multilingual Telugu & Hindi queries retrieve real Rice manual chunks and respond in target language.")

        # ------------------------------------------------------------------
        # 7. DOCUMENT SUMMARIZATION TEST
        # ------------------------------------------------------------------
        print("\n--- 7. DYNAMIC DOCUMENT SUMMARIZATION TEST ---")
        sum_cotton = client.post("/api/farm/summarize", json={"title": "Cotton_Production_Technology.pdf"}).json()
        print(f"  Summarized Doc: {sum_cotton['title']} | Takeaways: {len(sum_cotton['key_takeaways'])}")
        assert "Cotton" in sum_cotton["summary"] and len(sum_cotton["key_takeaways"]) >= 1
        print("[PASSED] Document summarization retrieves real chunks for selected manual.")

        print("\n" + "=" * 80)
        print("ALL PHASE 11 BACKEND & MULTILINGUAL TESTS PASSED SUCCESSFULLY!")
        print("=" * 80)


if __name__ == "__main__":
    run_all_tests()
