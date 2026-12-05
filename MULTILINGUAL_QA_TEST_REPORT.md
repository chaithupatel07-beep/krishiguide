# AgriAI – Multilingual Q&A Test Report (English • Telugu • Hindi)

## 1. Multilingual Dataset & Script Verification Summary

| Metric | English (`en`) | Telugu (`te`) | Hindi (`hi`) | Total |
| :--- | :---: | :---: | :---: | :---: |
| **Knowledge Bank Questions** | 315 | 315 | 315 | **945** |
| **Knowledge Bank Answers** | 315 | 315 | 315 | **945** |
| **Follow-up Questions (`3` per Q&A)** | 945 | 945 | 945 | **2,835** |
| **Unicode Script Validation (`\u0C00-\u0C7F` / `\u0900-\u097F`)** | 315 / 315 valid | 315 / 315 valid | 315 / 315 valid | **945 / 945 (100%)** |
| **Live RAG Test Queries (`test_phase15_qa_bank.py`)** | **20 / 20 Passed** | **12 / 12 Passed** | **12 / 12 Passed** | **44 / 44 Passed** |

- Confirmed `GET /api/qa/bank?language=...`, `GET /api/qa/bank/{question_id}?language=...`, and `GET /api/qa/suggestions?language=...` localize `question`, `answer`, and all `followups` dynamically while exposing complete trilingual (`question_en/te/hi`, `answer_en/te/hi`) fields for side-by-side comparison in the UI.
- Confirmed `POST /api/assistant/query` returns localized RAG headers, grounded manual passages, PDF sources, optional reference comparison (`matched_qa_id`, `reference_answer`), and localized follow-up chips matching the selected language (`English`, `Telugu`, or `Hindi`).

---

## 2. Knowledge Bank Sampled Live RAG Verification (`32 / 32 Passed`)

### English (`16 / 16 Passed`)
- `PADDY_001` (`ICAR_Paddy` / `ANGRAU_Andhra_Pradesh_Coastal_Rayalaseema_Guide.pdf`, `2` sources, `3` followups) — **PASS**
- `COTTON_001` (`ICAR_Soybean_Redgram_Sugarcane_Manual.pdf`, `2` sources, `3` followups) — **PASS**
- `CHILLI_001` (`ICAR_Chilli_Tomato_Vegetable_Guide.pdf`, `4` sources, `3` followups) — **PASS**
- `TOMATO_001` (`NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf`, `4` sources, `3` followups) — **PASS**
- `MAIZE_001` (`ICAR_Maize_Groundnut_Pulses_Manual.pdf`, `3` sources, `3` followups) — **PASS**
- `GROUNDNUT_001` (`ICAR_Soybean_Redgram_Sugarcane_Manual.pdf`, `3` sources, `3` followups) — **PASS**
- `REDGRAM_001` (`ICAR_Soybean_Redgram_Sugarcane_Manual.pdf`, `4` sources, `3` followups) — **PASS**
- `WHEAT_001` (`ICAR_Wheat_Complete_Production_Guide.pdf`, `3` sources, `3` followups) — **PASS**
- `SOYBEAN_001` (`ICAR_Soybean_Redgram_Sugarcane_Manual.pdf`, `3` sources, `3` followups) — **PASS**
- `SUGARCANE_001` (`ICAR_Soybean_Redgram_Sugarcane_Manual.pdf`, `2` sources, `3` followups) — **PASS**
- `MANGO_001` (`ICAR_Turmeric_Sugarcane_Soybean_Orchards.pdf`, `3` sources, `3` followups) — **PASS**
- `SOIL_001` (`Soil_Health_Guide.pdf`, `4` sources, `3` followups) — **PASS**
- `FERT_001` (`ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf`, `2` sources, `3` followups) — **PASS**
- `IRRIG_001` (`ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf`, `4` sources, `3` followups) — **PASS**
- `SCHEME_001` (`Government_Schemes.pdf`, `4` sources, `3` followups) — **PASS**
- `POSTHARV_001` (`ICAR_Paddy_Rice_Cultivation_Manual.pdf`, `3` sources, `3` followups) — **PASS**

### Telugu (`8 / 8 Passed`)
- `PADDY_002`: "వరి నాట్లు వేసే ముందు ప్రధాన పొలాన్ని ఎలా సిద్ధం చేయాలి?" (`3` sources, Telugu headers + `3` Telugu followups) — **PASS**
- `COTTON_002`: "పత్తి సాగుకు ఏ రకమైన నేలలు అత్యంత అనుకూలమైనవి?" (`4` sources, `3` Telugu followups) — **PASS**
- `CHILLI_002`: "మిరప నారుకుళ్ళు (Damping-off) రాకుండా ఆరోగ్యకరమైన నారుమడి ఎలా పెంచాలి?" (`4` sources, `3` Telugu followups) — **PASS**
- `TOMATO_002`: "వ్యాధి లేని దృఢమైన టమాటా నారును నారుమడిలో ఎలా పెంచాలి?" (`4` sources, `3` Telugu followups) — **PASS**
- `IRRIG_002`: "తుంపర సేద్యం (Sprinkler) అంటే ఏమిటి, ఏ పంటలకు వాడాలి మరియు జాగ్రత్తలు ఏవి?" (`3` sources, `3` Telugu followups) — **PASS**
- `FERT_002`: "పంట ఆరోగ్యం మరియు దిగుబడిలో ఎంఓపీ (MOP - పొటాష్) పాత్ర ఏమిటి?" (`2` sources, `3` Telugu followups) — **PASS**
- `SCHEME_002`: "పీఎం-కిసాన్ పథకానికి ఎవరు అర్హులు మరియు ఎవరికి వర్తించదు?" (`1` source, `3` Telugu followups) — **PASS**
- `ORGANIC_001`: "సేంద్రీయ వ్యవసాయం (Organic Farming) అంటే ఏమిటి..." (`1` source, `3` Telugu followups) — **PASS**

### Hindi (`8 / 8 Passed`)
- `PADDY_003`: "बुवाई से पहले स्वस्थ और भारी धान के बीजों का चयन कैसे करें?" (`3` sources, Hindi headers + `3` Hindi followups) — **PASS**
- `WHEAT_002`: "रबी गेहूं की बुवाई का सबसे अच्छा समय कब है और देरी का क्या असर होता है?" (`4` sources, `3` Hindi followups) — **PASS**
- `SOYBEAN_002`: "सोयाबीन बीज चयन में सावधानी और अंकुरण परीक्षण क्यों अत्यंत महत्वपूर्ण है?" (`4` sources, `3` Hindi followups) — **PASS**
- `SUGARCANE_002`: "गन्ना बुवाई से पहले खेत की तैयारी कैसे करें?" (`4` sources, `3` Hindi followups) — **PASS**
- `SOIL_002`: "मिट्टी की उर्वरता जांचने के लिए खेत से सही तरीके से मिट्टी का नमूना कैसे लें?" (`4` sources, `3` Hindi followups) — **PASS**
- `IRRIG_003`: "फसलों की सिंचाई कितने अंतराल पर करनी चाहिए?" (`4` sources, `3` Hindi followups) — **PASS**
- `SCHEME_003`: "प्रधानमंत्री फसल बीमा योजना (PMFBY) क्या है और किसान को कितना प्रीमियम देना होता है?" (`4` sources, `3` Hindi followups) — **PASS**
- `MODERN_001`: "सटीक खेती (Precision Agriculture) क्या है..." (`4` sources, `3` Hindi followups) — **PASS**

---

## 3. Out-of-Bank Dynamic Questions Verification (`12 / 12 Passed`)
Every novel question not verbatim present in the 315 Q&A Bank returned a live retrieved RAG response with grounded sources across all 3 languages:

| Language | Query Tested | Retrieved Top Source(s) | Status |
| :--- | :--- | :--- | :---: |
| **English** | Summer greengram seed rate & *Rhizobium* inoculation | `ICAR_Seed_Treatment_Germination_Nursery_Storage.pdf` (p.1, p.2) | **PASS** |
| **English** | Soil solarization with transparent polythene against damping-off | `Soil_Health_Guide.pdf` (p.12, p.8) | **PASS** |
| **English** | Potassium nitrate `13-0-45` foliar spray in cotton boll development | `Cotton_Production_Technology.pdf` (p.21), `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` (p.1) | **PASS** |
| **English** | Paddy grain moisture percentage for hermetic safe storage | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` (p.1), `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` (p.1) | **PASS** |
| **Telugu** | వరి నారుమడిలో జింక్ లోపం రాకుండా జాగ్రత్తలు (`Rice nursery Zn deficiency`) | `ICAR_Seed_Treatment_Germination_Nursery_Storage.pdf` (p.2, p.1) | **PASS** |
| **Telugu** | పత్తి పంటలో గులాబీ పురుగుకు లింగాకర్షక బుట్టలు (`Cotton PBW pheromone traps`) | `Cotton_Production_Technology.pdf` (p.21), `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` (p.1) | **PASS** |
| **Telugu** | నేల ఆరోగ్య కార్డు ద్వారా రైతులకు కలిగే ఉపయోగాలు (`Soil Health Card benefits`) | `Soil_Health_Guide.pdf` (p.12, p.8) | **PASS** |
| **Telugu** | టమాటా ఆకు ముడత వైరస్ & తెల్లదోమ నియంత్రణ (`Tomato ToLCV & whitefly`) | `ICAR_Leaf_Yellowing_Deficiencies_and_Blights.pdf` (p.2), `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` (p.2) | **PASS** |
| **Hindi** | गेहूं में पहली सिंचाई किस अवस्था पर करनी चाहिए (`Wheat first CRI irrigation`) | `ICAR_Kisan_Salahkar_Hindi_Margdarshika.pdf` (p.1), `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` (p.2) | **PASS** |
| **Hindi** | सोयाबीन में पीला मोजेक रोग की रोकथाम (`Soybean Yellow Mosaic control`) | `ICAR_Kisan_Salahkar_Hindi_Margdarshika.pdf` (p.1), `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` (p.1) | **PASS** |
| **Hindi** | ड्रिप सिंचाई से गन्ने में जल व उर्वरक बचत (`Sugarcane drip savings`) | `ICAR_Kisan_Salahkar_Hindi_Margdarshika.pdf` (p.1), `Irrigation_Scheduling.pdf` (p.11) | **PASS** |
| **Hindi** | PMFBY के तहत प्राकृतिक आपदा सूचना समय-सीमा (`PMFBY 72-hr intimation`) | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` (p.1, p.2) | **PASS** |
