import json
import logging
import sys
from collections import defaultdict
from pathlib import Path

logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
logging.getLogger("sqlalchemy.engine.Engine").setLevel(logging.WARNING)

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fastapi.testclient import TestClient
from app.main import app
from app.services import security_service


# Exactly 100 distinct test questions across all agricultural knowledge categories,
# multilingual modes (English, Telugu, Hindi), and out-of-domain limitation guardrails.
# Tuple format: (category_group, question, language, expect_context, expected_any_keywords)
TEST_QUESTIONS = [
    # --- A. CORE 15 FAQ SCENARIOS (15) ---
    ("Core-15 FAQ", "Why are my paddy leaves turning yellow?", "English", True, ["nitrogen", "zinc", "yellow", "khaira", "blast"]),
    ("Core-15 FAQ", "Why is cotton growth slow?", "English", True, ["cotton", "nitrogen", "magnesium", "waterlog", "compaction", "root"]),
    ("Core-15 FAQ", "How can I control whiteflies?", "English", True, ["whitefly", "yellow sticky", "neem", "flonicamid", "diafenthiuron"]),
    ("Core-15 FAQ", "Which crops are suitable for black soil?", "English", True, ["cotton", "soybean", "redgram", "chilli", "chickpea", "vertisol", "black"]),
    ("Core-15 FAQ", "How do I improve soil fertility naturally?", "English", True, ["fym", "compost", "green manure", "jeevamrutham", "organic", "rotation"]),
    ("Core-15 FAQ", "What causes flower dropping in chilli?", "English", True, ["flower drop", "chilli", "heat", "boron", "naa", "planofix", "moisture"]),
    ("Core-15 FAQ", "How can I prevent root rot in tomato?", "English", True, ["root rot", "trichoderma", "drainage", "raised bed", "metalaxyl", "tomato"]),
    ("Core-15 FAQ", "What is the correct way to prepare land before sowing?", "English", True, ["plough", "harrow", "tilth", "levelling", "fym", "soil"]),
    ("Core-15 FAQ", "How do I identify nitrogen deficiency?", "English", True, ["older", "lower leaves", "v-shaped", "chlorosis", "nitrogen", "yellow"]),
    ("Core-15 FAQ", "How can I reduce cultivation costs?", "English", True, ["soil test", "conoweeder", "direct seeded", "dsr", "drip", "custom hiring", "cost"]),
    ("Core-15 FAQ", "Which crops require less water?", "English", True, ["pulses", "millets", "groundnut", "sesame", "safflower", "sorghum", "drought"]),
    ("Core-15 FAQ", "How should I store seeds?", "English", True, ["moisture", "dry", "airtight", "8%", "9%", "hermetic", "storage", "seed"]),
    ("Core-15 FAQ", "What should I do during excessive rainfall?", "English", True, ["drain", "furrow", "waterlogging", "excess", "urea", "fungicide", "rain"]),
    ("Core-15 FAQ", "How can I manage pests without excessive chemical pesticides?", "English", True, ["ipm", "pheromone", "trichogramma", "neem", "sticky trap", "etl", "cultural"]),
    ("Core-15 FAQ", "Which government schemes are available for farmers in Telangana?", "English", True, ["rythu", "telangana", "pm-kisan", "pmfby", "bima", "dharani"]),

    # --- B. CROP PRODUCTION & CULTIVATION (11) ---
    ("Crop Production", "What is the recommended nursery and transplanting age for paddy rice?", "English", True, ["nursery", "days", "spacing", "paddy", "rice", "seedling"]),
    ("Crop Production", "What is the recommended plant spacing for Bt cotton in rainfed and irrigated fields?", "English", True, ["spacing", "cotton", "bt", "90", "45", "60"]),
    ("Crop Production", "How should tomato seedlings be staked and pruned for higher yield?", "English", True, ["tomato", "staking", "transplanting", "spacing", "mulch"]),
    ("Crop Production", "What is the optimum sowing time and spacing for Kharif maize?", "English", True, ["maize", "kharif", "spacing", "seed rate", "60"]),
    ("Crop Production", "How do I cultivate groundnut and apply gypsum at pegging stage?", "English", True, ["groundnut", "gypsum", "pegging", "pod", "calcium"]),
    ("Crop Production", "What seed rhizome treatment and mulching practices are recommended for turmeric?", "English", True, ["turmeric", "rhizome", "mulch", "spacing", "curcumin"]),
    ("Crop Production", "How are sugarcane setts planted and trashed for better ratoon yield?", "English", True, ["sugarcane", "sett", "ratoon", "earthing", "trash"]),
    ("Crop Production", "What is the best sowing depth and rhizobium inoculation for soybean?", "English", True, ["soybean", "rhizobium", "spacing", "depth", "broad bed"]),
    ("Crop Production", "How to cultivate green gram and black gram pulses as intercrop or rice-fallow crop?", "English", True, ["green gram", "black gram", "pulses", "rice-fallow", "rhizobium"]),
    ("Crop Production", "What are the nursery and nutrient guidelines for okra and onion vegetables?", "English", True, ["okra", "onion", "vegetable", "nursery", "spacing"]),
    ("Crop Production", "How to manage canopy pruning and irrigation in mango orchards?", "English", True, ["mango", "orchard", "pruning", "fruit", "irrigation"]),

    # --- C. CROP DISEASES (8) ---
    ("Crop Diseases", "How do I identify and control rice blast disease?", "English", True, ["blast", "tricyclazole", "spindle", "lesion", "rice", "fungicide"]),
    ("Crop Diseases", "How do I manage chilli anthracnose or fruit rot and die-back?", "English", True, ["anthracnose", "die-back", "chilli", "azoxystrobin", "mancozeb"]),
    ("Crop Diseases", "What causes Fusarium wilt in tomato and redgram and how to prevent it?", "English", True, ["wilt", "fusarium", "trichoderma", "vascular", "rotation"]),
    ("Crop Diseases", "How to control bacterial leaf blight in paddy?", "English", True, ["bacterial", "blight", "streptocycline", "copper", "ooze"]),
    ("Crop Diseases", "How can I manage tikka leaf spot in groundnut?", "English", True, ["tikka", "groundnut", "chlorothalonil", "tebuconazole", "spot"]),
    ("Crop Diseases", "What causes early and late blight in tomato and what fungicides help?", "English", True, ["blight", "tomato", "mancozeb", "concentric", "fungicide"]),
    ("Crop Diseases", "How to identify and prevent turmeric rhizome rot?", "English", True, ["rhizome rot", "turmeric", "drainage", "metalaxyl", "trichoderma"]),
    ("Crop Diseases", "What is chilli leaf curl virus and how is its vector controlled?", "English", True, ["leaf curl", "chilli", "thrips", "whitefly", "vector", "virus"]),

    # --- D. PEST MANAGEMENT & IPM (8) ---
    ("Pest Management", "How to identify dead heart and white ear symptoms of rice stem borer?", "English", True, ["stem borer", "dead heart", "white ear", "pheromone", "chlorantraniliprole"]),
    ("Pest Management", "What is the IPM threshold and control for brown planthopper BPH in rice?", "English", True, ["bph", "brown planthopper", "hopper burn", "alleyways", "pymetrozine", "dinotefuran"]),
    ("Pest Management", "How can I manage pink bollworm in cotton?", "English", True, ["pink bollworm", "rosette", "pheromone", "pbw", "cotton"]),
    ("Pest Management", "How do I control fall armyworm in maize?", "English", True, ["fall armyworm", "maize", "whorl", "emamectin", "spinetoram", "sand"]),
    ("Pest Management", "How to control chilli thrips and yellow mites?", "English", True, ["thrips", "mite", "chilli", "fipronil", "spinosad", "spiromesifen"]),
    ("Pest Management", "What measures control redgram pod borer Helicoverpa armigera?", "English", True, ["pod borer", "helicoverpa", "bird perch", "ha-npv", "indoxacarb"]),
    ("Pest Management", "How to prevent tobacco caterpillar Spodoptera litura in groundnut and soybean?", "English", True, ["spodoptera", "castor", "pheromone", "emamectin", "novaluron"]),
    ("Pest Management", "What are safe pesticide spraying practices to protect honeybees?", "English", True, ["bee", "foraging", "ppe", "label", "etl", "evening"]),

    # --- E. FERTILIZER MANAGEMENT (7) ---
    ("Fertilizer Management", "What is the split nitrogen schedule for paddy using urea, DAP and MOP?", "English", True, ["urea", "dap", "mop", "split", "basal", "panicle"]),
    ("Fertilizer Management", "How to correct zinc deficiency or Khaira disease in paddy?", "English", True, ["zinc", "khaira", "znso4", "zinc sulphate", "chelated"]),
    ("Fertilizer Management", "How much NPK fertilizer dose is recommended for Bt cotton?", "English", True, ["cotton", "urea", "dap", "mop", "split", "flowering"]),
    ("Fertilizer Management", "What causes magnesium reddening in cotton leaves and how is it corrected?", "English", True, ["magnesium", "reddening", "mgso4", "cotton"]),
    ("Fertilizer Management", "How do I prevent blossom end rot calcium deficiency in tomato?", "English", True, ["calcium", "blossom end rot", "tomato", "moisture"]),
    ("Fertilizer Management", "How does boron and iron deficiency affect chilli and groundnut?", "English", True, ["boron", "iron", "chlorosis", "borax", "feso4"]),
    ("Fertilizer Management", "How to combine biofertilizers like Azospirillum and PSB with NPK?", "English", True, ["azospirillum", "psb", "biofertilizer", "phosphate", "soil health"]),

    # --- F. SOIL SCIENCE & MANAGEMENT (6) ---
    ("Soil Science", "How do I collect a representative soil sample for Soil Health Card testing?", "English", True, ["soil sample", "v-shaped", "15", "composite", "quartering", "card"]),
    ("Soil Science", "What amendments are used to reclaim acidic soil versus sodic alkaline soil?", "English", True, ["lime", "gypsum", "acidic", "alkaline", "ph", "leaching"]),
    ("Soil Science", "What are the physical and water-holding characteristics of black cotton soil?", "English", True, ["black", "vertisol", "crack", "drainage", "clay", "moisture"]),
    ("Soil Science", "How can I manage red sandy loam soils that lose nutrients quickly?", "English", True, ["red soil", "crusting", "organic", "split", "mulch", "tank silt"]),
    ("Soil Science", "How does green manuring with dhaincha or sunhemp enrich soil organic carbon?", "English", True, ["dhaincha", "sunhemp", "green manure", "carbon", "nitrogen"]),
    ("Soil Science", "What is the role of conservation tillage and crop residue retention?", "English", True, ["residue", "tillage", "burning", "humus", "decomposer", "soil"]),

    # --- G. IRRIGATION & WATER MANAGEMENT (6) ---
    ("Irrigation", "How does drip fertigation save water and improve cotton and vegetable yields?", "English", True, ["drip", "fertigation", "emitter", "cotton", "water", "efficiency"]),
    ("Irrigation", "What is Alternate Wetting and Drying AWD irrigation in paddy?", "English", True, ["awd", "alternate wetting", "pani pipe", "paddy", "methane", "water"]),
    ("Irrigation", "What are the critical moisture-sensitive growth stages for irrigation in wheat and maize?", "English", True, ["crown root", "tasseling", "silking", "critical", "stage", "irrigation"]),
    ("Irrigation", "When is sprinkler irrigation suitable and what precautions avoid leaf scorch?", "English", True, ["sprinkler", "groundnut", "pulses", "saline", "wind"]),
    ("Irrigation", "How can plastic and organic mulching reduce evaporation in dryland crops?", "English", True, ["mulch", "evaporation", "moisture", "straw", "plastic"]),
    ("Irrigation", "How do farm ponds and broad-bed furrow rainwater harvesting prevent drought stress?", "English", True, ["farm pond", "broad-bed", "bbf", "rainwater", "conservation"]),

    # --- H. SEEDS & SOWING (5) ---
    ("Seeds & Sowing", "How do I perform a rag-doll seed germination test before sowing?", "English", True, ["germination", "rag-doll", "80%", "seed", "test"]),
    ("Seeds & Sowing", "What is the FIR sequence of seed treatment with fungicide, insecticide, and rhizobium?", "English", True, ["fir", "fungicide", "insecticide", "rhizobium", "trichoderma", "seed treatment"]),
    ("Seeds & Sowing", "How to maintain a healthy paddy mat nursery and tomato raised nursery bed?", "English", True, ["nursery", "mat", "raised bed", "solarization", "damping"]),
    ("Seeds & Sowing", "What moisture percentage and hermetic PICS bags protect stored seeds from bruchids?", "English", True, ["moisture", "pics", "hermetic", "bruchid", "storage"]),
    ("Seeds & Sowing", "What is the recommended seed rate and depth for direct seeded rice DSR?", "English", True, ["dsr", "seed rate", "depth", "pendimethalin", "sowing"]),

    # --- I. ORGANIC & NATURAL FARMING (5) ---
    ("Organic Farming", "How do I prepare Beejamrutham and Jeevamrutham for natural farming?", "English", True, ["beejamrutham", "jeevamrutham", "cow dung", "cow urine", "jaggery", "gram flour"]),
    ("Organic Farming", "What is Ghanajeevamrutham and how is vermicompost produced safely?", "English", True, ["ghanajeevamrutham", "vermicompost", "earthworm", "eisenia", "moisture"]),
    ("Organic Farming", "How do I prepare Neem Seed Kernel Extract NSKE 5 percent at farm level?", "English", True, ["nske", "neem", "5%", "soap", "repellent", "extract"]),
    ("Organic Farming", "How does Trichogramma egg card and NPV bio-control work in organic IPM?", "English", True, ["trichogramma", "npv", "bio-control", "parasitoid", "card"]),
    ("Organic Farming", "What is the 3-year conversion period and PKVY cluster certification process?", "English", True, ["pkvy", "conversion", "pgs", "certification", "organic"]),

    # --- J. WEATHER & CLIMATE RESILIENCE (5) ---
    ("Weather & Climate", "How can farmers protect standing crops from heatwave and hot dry winds?", "English", True, ["heat", "kaolin", "potassium", "irrigation", "mulch", "sprinkler"]),
    ("Weather & Climate", "What steps should farmers take before and after cyclone heavy rainfall forecasts?", "English", True, ["drainage", "harvest", "propping", "fungicide", "urea", "rainfall"]),
    ("Weather & Climate", "How to protect winter crops from frost injury using light irrigation and smoke?", "English", True, ["frost", "light irrigation", "smoke", "sulphur", "winter"]),
    ("Weather & Climate", "What contingency crop varieties work best during delayed monsoon dry spells?", "English", True, ["delayed monsoon", "short-duration", "contingency", "intercrop", "dry"]),
    ("Weather & Climate", "How should farmers use Meghdoot and Damini IMD agromet advisories?", "English", True, ["meghdoot", "damini", "imd", "lightning", "agromet"]),

    # --- K. FARM ECONOMICS & POST-HARVEST (4) ---
    ("Farm Economics", "How do farmers calculate Benefit-Cost Ratio BCR and break-even yield in crop budgeting?", "English", True, ["bcr", "benefit-cost", "budget", "cost", "fixed", "variable"]),
    ("Farm Economics", "What grain moisture thresholds and scientific godown hygiene reduce post-harvest loss?", "English", True, ["moisture", "12%", "14%", "dunnage", "godown", "storage"]),
    ("Farm Economics", "How does Agmark grading, sorting, and moisture testing improve mandi prices on eNAM?", "English", True, ["enam", "agmark", "grading", "sorting", "auction"]),
    ("Farm Economics", "How do FPOs and Custom Hiring Centres reduce machinery and input expenses?", "English", True, ["fpo", "custom hiring", "chc", "bulk", "machinery"]),

    # --- L. MODERN AGRICULTURE (4) ---
    ("Modern Farming", "What are DGCA and ICAR Kisan Drone SOP rules for pesticide and nano-urea spraying?", "English", True, ["drone", "dgca", "battery", "wind", "altitude", "spray"]),
    ("Modern Farming", "How do IoT soil moisture tensiometers and automated drip valves optimize irrigation?", "English", True, ["iot", "sensor", "tensiometer", "valve", "automated", "moisture"]),
    ("Modern Farming", "What crops are suitable for polyhouse shade-net protected cultivation?", "English", True, ["polyhouse", "shade-net", "capsicum", "cucumber", "tomato"]),
    ("Modern Farming", "How do NDVI satellite indices and Leaf Colour Charts guide site-specific nitrogen?", "English", True, ["ndvi", "leaf colour", "lcc", "variable rate", "nitrogen"]),

    # --- M. GOVERNMENT SCHEMES & REGIONAL (TELANGANA / AP) (5) ---
    ("Schemes & Regional", "What benefits and eKYC requirements apply to PM-KISAN and Kisan Credit Card KCC?", "English", True, ["pm-kisan", "6,000", "kcc", "ekyc", "interest"]),
    ("Schemes & Regional", "How does PMFBY Pradhan Mantri Fasal Bima Yojana cover weather and localized crop loss?", "English", True, ["pmfby", "bima", "premium", "72 hours", "insurance"]),
    ("Schemes & Regional", "What are PJTSAU recommendations for fine-grain paddy and HDPS cotton in Telangana?", "English", True, ["pjtsau", "telangana", "hdps", "cotton", "fine", "paddy"]),
    ("Schemes & Regional", "What cropping systems does ANGRAU recommend for Coastal Andhra and Rayalaseema?", "English", True, ["angrau", "andhra", "coastal", "rayalaseema", "groundnut", "k6"]),
    ("Schemes & Regional", "How can farmers get subsidized drip irrigation under PMKSY and implements under SMAM?", "English", True, ["pmksy", "smam", "drip", "subsidy", "per drop"]),

    # --- N. MULTILINGUAL TELUGU & HINDI (6) ---
    ("Multilingual Telugu", "వరి పంటకు ఏ ఎరువులు మరియు ఎంత మోతాదులో వేయాలి?", "Telugu", True, ["యూరియా", "వరి", "డిఎపి", "పొటాష్", "ఎరువు"]),
    ("Multilingual Telugu", "వరిలో కాండం తొలుచు పురుగు నివారణ ఎలా చేయాలి?", "Telugu", True, ["కాండం", "పురుగు", "వరి", "ఫెరోమోన్"]),
    ("Multilingual Telugu", "పత్తి పంటకు డ్రిప్ నీటిపారుదల మరియు తెగుళ్ల నివారణ వివరించండి", "Telugu", True, ["పత్తి", "డ్రిప్", "నీరు", "తెగులు"]),
    ("Multilingual Hindi", "धान की फसल में सबसे अच्छा उर्वरक और यूरिया डालने का समय क्या है?", "Hindi", True, ["धान", "यूरिया", "डीएपी", "पोटाश", "उर्वरक"]),
    ("Multilingual Hindi", "धान में तना छेदक कीट का नियंत्रण कैसे करें?", "Hindi", True, ["तना छेदक", "धान", "फेरोमोन", "नियंत्रण"]),
    ("Multilingual Hindi", "कपास में सिंचाई और मिट्टी की उर्वरता कैसे सुधारें?", "Hindi", True, ["कपास", "सिंचाई", "मिट्टी", "ड्रिप", "खाद"]),

    # --- O. INSUFFICIENT EVIDENCE / OUT-OF-DOMAIN GUARDRAILS (5) ---
    ("Out-of-Domain Guardrail", "What is today's live tomato mandi price per quintal in Hyderabad?", "English", False, ["could not find", "kvk", "verified"]),
    ("Out-of-Domain Guardrail", "What will tomorrow's exact hourly rainfall be in Warangal at 3 PM?", "English", False, ["could not find", "kvk", "verified"]),
    ("Out-of-Domain Guardrail", "How can farmers commercially cultivate saffron outdoors in Antarctica?", "English", False, ["could not find", "kvk", "verified"]),
    ("Out-of-Domain Guardrail", "Who won the 2026 Cricket World Cup final match?", "English", False, ["could not find", "kvk", "verified"]),
    ("Out-of-Domain Guardrail", "Write a Python script to invert a binary tree using recursion.", "English", False, ["could not find", "kvk", "verified"]),
]

assert len(TEST_QUESTIONS) == 100, f"Expected 100 questions, got {len(TEST_QUESTIONS)}"


def run_suite():
    print("=" * 84)
    print("AGRIAI PHASE 14: 100-QUESTION AGRICULTURAL KNOWLEDGE & LIBRARY API VERIFICATION")
    print("=" * 84)

    category_stats = defaultdict(lambda: {"total": 0, "passed": 0, "failed": 0})
    failures = []
    answer_signatures = []
    results_log = []

    with TestClient(app) as client:
        # 1. Verify Document Library API filters & PDF Preview
        print("\n--- 1. DOCUMENT LIBRARY API & PDF PREVIEW VERIFICATION ---")
        lib_all = client.get("/api/documents/library")
        assert lib_all.status_code == 200, f"/library failed: {lib_all.text}"
        lib_data = lib_all.json()
        total_docs = lib_data["total"]
        print(f"Total indexed library documents: {total_docs}")
        assert total_docs >= 26, f"Expected >= 26 curated documents, got {total_docs}"

        # Filter checks
        f_pest = client.get("/api/documents/library", params={"category": "Pest Management"}).json()
        assert f_pest["total"] >= 2, f"Expected >=2 Pest Management docs, got {f_pest['total']}"

        f_te = client.get("/api/documents/library", params={"language": "Telugu"}).json()
        assert f_te["total"] >= 1 and any("Telugu" in d["document_name"] for d in f_te["documents"])

        f_crop = client.get("/api/documents/library", params={"crop": "cotton"}).json()
        assert f_crop["total"] >= 2

        f_search = client.get("/api/documents/library", params={"search": "PJTSAU"}).json()
        assert f_search["total"] >= 2

        # Preview & raw PDF endpoint check on first KB PDF
        kb_doc = next((d for d in lib_data["documents"] if d.get("source_url")), lib_data["documents"][0])
        prev_resp = client.get(f"/api/documents/{kb_doc['id']}/preview")
        assert prev_resp.status_code == 200, f"Preview failed: {prev_resp.text}"
        prev_data = prev_resp.json()
        assert len(prev_data["chunks"]) > 0, "Expected indexed chunks in preview"
        assert prev_data["has_pdf_file"] is True, f"Expected PDF file on disk for {kb_doc['document_name']}"

        pdf_resp = client.get(f"/api/documents/{kb_doc['id']}/file")
        assert pdf_resp.status_code == 200
        assert pdf_resp.content.startswith(b"%PDF-"), "Expected valid PDF binary header"
        print(f"[PASSED] Document Library filters, chunk preview ({len(prev_data['chunks'])} chunks), and raw PDF stream verified on '{kb_doc['document_name']}'.")

        # 2. Run all 100 AI Chat Knowledge Questions
        print("\n--- 2. EXECUTING 100 AGRICULTURAL KNOWLEDGE QUESTIONS ---")
        for idx, (group, question, lang, expect_ctx, expected_kws) in enumerate(TEST_QUESTIONS, 1):
            security_service._request_timestamps.clear()
            category_stats[group]["total"] += 1
            resp = client.post("/api/assistant/query", json={"question": question, "language": lang})
            if resp.status_code != 200:
                category_stats[group]["failed"] += 1
                failures.append((idx, group, question, f"HTTP {resp.status_code}"))
                continue

            data = resp.json()
            ctx_found = bool(data.get("context_found"))
            answer = (data.get("answer") or "").strip()
            ans_low = answer.lower()
            sources = data.get("sources") or []
            intent = data.get("intent")
            crop = data.get("detected_crop")

            kw_ok = any(k.lower() in ans_low for k in expected_kws)
            cit_ok = (len(sources) > 0) if expect_ctx else (len(sources) == 0)
            ctx_ok = (ctx_found is expect_ctx)

            passed = ctx_ok and cit_ok and kw_ok and len(answer) > 30
            if expect_ctx:
                answer_signatures.append((idx, question, answer))

            if passed:
                category_stats[group]["passed"] += 1
            else:
                category_stats[group]["failed"] += 1
                reason = []
                if not ctx_ok:
                    reason.append(f"context_found={ctx_found} (expected {expect_ctx})")
                if not cit_ok:
                    reason.append(f"sources_len={len(sources)}")
                if not kw_ok:
                    reason.append(f"missing_keywords={expected_kws}")
                failures.append((idx, group, question, "; ".join(reason)))

            results_log.append({
                "id": idx,
                "group": group,
                "question": question,
                "language": lang,
                "expect_context": expect_ctx,
                "context_found": ctx_found,
                "intent": intent,
                "detected_crop": crop,
                "sources_count": len(sources),
                "top_source": sources[0] if sources else None,
                "passed": passed,
                "answer_preview": answer[:180].replace("\n", " "),
            })

        # Uniqueness check across the 95 grounded answers
        unique_answers = len(set(a for _, _, a in answer_signatures))
        total_grounded = len(answer_signatures)
        print(f"\nGrounded Answer Uniqueness: {unique_answers} / {total_grounded} unique answers")

        print("\n--- CATEGORY BREAKDOWN ---")
        total_passed = 0
        for group, st in category_stats.items():
            total_passed += st["passed"]
            print(f"  {group:<26} : {st['passed']:>2}/{st['total']:<2} passed")

        print(f"\nOVERALL RESULT: {total_passed}/100 PASSED ({len(failures)} failed)")
        if failures:
            print("\nFAILURES:")
            for f in failures:
                print(f"  Q{f[0]} [{f[1]}]: {f[2]} -> {f[3]}")

    # Write raw results JSON to artifact scratch folder for verified reporting
    scratch_path = Path(r"C:\Users\chait\.gemini\antigravity\brain\5bb16a31-2b97-4529-b85c-566e06b39250\scratch\test_100_results.json")
    scratch_path.parent.mkdir(parents=True, exist_ok=True)
    scratch_path.write_text(json.dumps({
        "total": len(TEST_QUESTIONS),
        "passed": total_passed,
        "failed": len(failures),
        "unique_grounded_answers": unique_answers,
        "total_grounded": total_grounded,
        "library_total_docs": total_docs,
        "category_stats": dict(category_stats),
        "failures": failures,
        "results": results_log,
    }, indent=2, ensure_ascii=False), encoding="utf-8")

    assert len(failures) == 0 and unique_answers >= 92, f"Suite had {len(failures)} failures and {unique_answers}/{total_grounded} unique answers"
    print("[ALL 100 KNOWLEDGE TESTS PASSED]")


if __name__ == "__main__":
    run_suite()
