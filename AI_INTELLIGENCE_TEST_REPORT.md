# AgriAI – AI Intelligence Audit & Test Report

**Project:** AgriAI – AI Smart Farming Assistant Using Retrieval-Augmented Generation (RAG)  
**Date:** December 4, 2026  

---

## 1. Root Causes Identified (Phase 1 Audit)

1. **Missing Intent Detection & Query Processing in RAG (`rag.py`, `gemini_service.py`):**
   - `RAGPipeline.query()` passed raw user questions straight to `EmbeddingService.embed_text()` without identifying agricultural intent (fertilizer vs pest vs irrigation vs soil vs schemes), crop name, plant part, or cross-lingual Telugu/Hindi keywords.
   - `gemini_service.py` used a single generic prompt for all agricultural topics and, when `GEMINI_API_KEY` was unset, returned unformatted raw chunk excerpts without intent-specific structure.
2. **Incomplete Topic/Crop Filtering & Sparse Seed Passages (`vector_search.py`, `hybrid_search.py`, `seed_service.py`):**
   - `VectorSearchService` passed `category=None, crop=None` during chat queries and only searched `BM25` across initial semantic candidates, allowing off-topic passages to bleed into results.
   - `seed_service.py` lacked dedicated passages for Cotton irrigation, Tomato mulching/water-saving, Soil fertility improvement, and Chilli Leaf Curl/Damping Off, and chunk `meta_info` lacked `topic` and `crop` metadata tags.
3. **Static / Overly Permissive Crop Recommendation Rules (`backend/app/api/farm.py`, `farm_service.py`, `src/App.jsx`):**
   - `recommend_crops` evaluated only `soil_ph`, `rainfall`, and `black`/`clay` substrings while completely ignoring `season`, `water_availability`, `temperature`, `irrigation_method`, and `previous_crop`. As a result, most farmers received the exact same 3 crops (`Rice`, `Maize`, `Groundnut`).
   - `src/App.jsx` also returned a hardcoded 3-crop fallback array on request failure and lacked inputs for water availability, temperature, irrigation method, and previous crop.
4. **Hardcoded Summarizer & Frontend Chat Fallback (`backend/app/api/farm.py`, `src/App.jsx`):**
   - `/api/farm/summarize` ignored the requested document title/content and returned a fixed Rice summary.
   - `handleSendMessage` in `src/App.jsx` silently replaced unreachable backend responses with static keyword-matched fallback strings and did not persist `conversation_id` across turns.
5. **Diagnostic Uncertainty & Plant-Part Coverage (`agronomy_service.py`, `src/App.jsx`):**
   - Pest diagnosis lacked a `Seeds` plant-part option and returned confident high-match diagnoses even when symptoms were left blank on generic leaf queries.
   - Fertilizer and irrigation lacked explicit disclaimers when soil test NPK or live weather APIs were absent.
6. **Offline Embedding Startup Delay (`embeddings.py`):**
   - `SentenceTransformer("all-MiniLM-L6-v2")` retried HuggingFace Hub network requests multiple times when offline instead of loading cached local weights immediately.

---

## 2. Files Created & Modified

### New Backend Modules
- [`backend/app/services/intent_detection.py`](backend/app/services/intent_detection.py): Extracts agricultural intent (`fertilizer`, `pest_management`, `disease_identification`, `irrigation`, `soil_management`, `crop_selection`, `government_schemes`, `weather_advisory`, `general_agriculture`), normalized crops (English/Telugu/Hindi synonyms), plant parts, soil types, and seasons.
- [`backend/app/services/query_processor.py`](backend/app/services/query_processor.py): Enforces input sanitization and rate limiting, auto-detects/preserves language (`English`, `Telugu`, `Hindi`), and performs cross-lingual query expansion for Telugu/Hindi agricultural queries.
- [`backend/app/services/context_builder.py`](backend/app/services/context_builder.py): Generates intent-specific Gemini prompts and structured, grounded evidence synthesis across all intents in English, Telugu, and Hindi.
- [`backend/test_ai_intelligence_audit.py`](backend/test_ai_intelligence_audit.py): End-to-end Phase 11 live FastAPI `TestClient` verification script.

### Modified Backend Files
- [`backend/app/services/rag.py`](backend/app/services/rag.py): Integrates `QueryProcessor`, topic/crop-filtered `VectorSearchService`, `ContextBuilder`, and `gemini_service`.
- [`backend/app/services/gemini_service.py`](backend/app/services/gemini_service.py): Uses intent-specific prompts via `ContextBuilder` for `gemini-2.0-flash` and structured grounded synthesis when `GEMINI_API_KEY` is unavailable.
- [`backend/app/services/vector_search.py`](backend/app/services/vector_search.py): Expands semantic candidate retrieval and feeds accessible DB chunks + metadata into `HybridSearchService`.
- [`backend/app/services/hybrid_search.py`](backend/app/services/hybrid_search.py): Implements crop/topic affinity boosting, cross-topic penalties, and near-duplicate chunk removal.
- [`backend/app/services/seed_service.py`](backend/app/services/seed_service.py): Adds verified ICAR chunks for Cotton irrigation, Tomato water-saving, Soil fertility, and Chilli diseases, plus `topic`/`crop` chunk metadata sync on startup.
- [`backend/app/services/embeddings.py`](backend/app/services/embeddings.py): Loads cached `all-MiniLM-L6-v2` weights via `local_files_only=True` first to prevent offline retry delays.
- [`backend/app/services/agronomy_service.py`](backend/app/services/agronomy_service.py): Adds `recommend_crops_dynamic()` multi-parameter scoring engine, pest `Seeds` support + insufficient-symptom clarification (`needs_more_info`), fertilizer soil-test limitation notes + pH/irrigation adjustments, and irrigation temperature/rainfall/weather-disclaimer handling.
- [`backend/app/services/farm_service.py`](backend/app/services/farm_service.py): Delegates `recommend_crops` to `AgronomyService.recommend_crops_dynamic`.
- [`backend/app/api/farm.py`](backend/app/api/farm.py) & [`backend/app/main.py`](backend/app/main.py): Wires dynamic crop recommendation, water/temperature irrigation parameters, and real DB-backed `/api/farm/summarize`.
- [`backend/app/schemas/chat.py`](backend/app/schemas/chat.py), [`backend/app/api/chat.py`](backend/app/api/chat.py), & [`backend/app/services/chat_service.py`](backend/app/services/chat_service.py): Exposes `intent`, `detected_crop`, `generation_mode`, `llm_model`, and `context_found` in chat responses.

### Modified Frontend Files
- [`src/App.jsx`](src/App.jsx) & [`frontend/src/App.jsx`](frontend/src/App.jsx): Removed silent hardcoded AI chat catch fallback (now surfaces explicit backend error when unreachable), preserved `conversation_id`, displays intent/crop badges & dynamic sources, expanded Crop Recommendation & Irrigation inputs, added `Seeds` plant part & clarification card in Pest Diagnosis, and wired dynamic manual Summarization.
- [`src/agronomyEngine.js`](src/agronomyEngine.js) & [`frontend/src/agronomyEngine.js`](frontend/src/agronomyEngine.js): Added `recommendCropsClient` dynamic scoring engine and offline weather disclaimer.

---

## 3. Features Corrected

1. **Unique, Intent-Aware AI Chat Answers:** Different questions invoke distinct intents, crop/topic metadata filters, retrieved ICAR passages, prompt structures, and real page citations.
2. **Dynamic Crop Recommendation:** Evaluates soil texture, pH, season, water availability, temperature, rainfall, irrigation method, nitrogen, and previous crop rotation independently without fixed crop outputs or fabricated profit numbers.
3. **Stoichiometric Fertilizer Guidance:** Dynamically scales N-P-K by area, subtracts DAP Nitrogen from Urea, adjusts for soil pH & irrigation method, and clearly labels estimates when Soil Health Card NPK values are absent.
4. **Dynamic Irrigation Scheduling:** Computes crop-specific daily water (mm/day and liters/day) across Rice, Cotton, Chilli, Tomato, Maize, and Groundnut with temperature/rainfall/water-availability sensitivity and weather disclaimer.
5. **Intelligent Pest & Disease Hub:** Supports Rice, Cotton, Chilli, Tomato, Maize, Groundnut across Roots, Stem, Leaves, Flowers, Fruits, and Seeds, and requests clarification (`needs_more_info: true`) when symptoms are insufficient.
6. **Multilingual AI Support:** Supports English, Telugu (`తెలుగు`), and Hindi (`हिंदी`) queries and localized structured responses.
7. **Dynamic Document Summarizer:** Retrieves real indexed database chunks for the selected manual.

---

## 4. Phase 11 Test Questions & Actual Observed Results

Executed `backend/test_ai_intelligence_audit.py` against FastAPI `TestClient(app)` (exit code `0`) after final backend edits, and `npm run build` (exit code `0`, `✓ built in 5.52s`) after final frontend edits:

### A. AI Chat Engine Tests (`POST /api/assistant/query`)

| Test | Question | Detected Intent | Detected Crop | Top Retrieved Sources | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Test 1 | What is the best fertilizer for paddy? | `fertilizer` | `rice` | `Rice_Cultivation_Manual.pdf (Page 12)` | **PASSED** (Unique answer) |
| Test 2 | How can I control stem borer in rice? | `pest_management` | `rice` | `Rice_Cultivation_Manual.pdf (Page 15)`, `Pest_Management.pdf (Page 5)` | **PASSED** (Unique answer) |
| Test 3 | What irrigation method is suitable for cotton? | `irrigation` | `cotton` | `Irrigation_Scheduling.pdf (Page 15)`, `Cotton_Production_Technology.pdf (Page 8)` | **PASSED** (Unique answer) |
| Test 4 | How can I improve soil fertility? | `soil_management` | `None` | `Soil_Health_Guide.pdf (Page 12)`, `Soil_Health_Guide.pdf (Page 8)` | **PASSED** (Unique answer) |
| Test 5 | What are the common diseases affecting chilli? | `disease_identification` | `chilli` | `Chilli_Crop_Management.pdf (Page 26)`, `Chilli_Crop_Management.pdf (Page 31)` | **PASSED** (Unique answer) |
| Test 6 | How can I save water during tomato cultivation? | `irrigation` | `tomato` | `Irrigation_Scheduling.pdf (Page 11)`, `Precision_Farming_IoT_Sensors.pdf (Page 4)` | **PASSED** (Unique answer) |
| Test 7 | Which government schemes support small farmers? | `government_schemes` | `None` | `Government_Schemes.pdf (Page 4)`, `Government_Schemes.pdf (Page 2)` | **PASSED** (Unique answer) |

### B. Crop Recommendation Tests (`POST /api/farm/recommend-crops`)
- **Case 1 (Black soil, Low water, Summer, 38°C):** `['Green Gram / Black Gram (Mung/Urad Pulses)', 'Sesame / Sunflower (Oilseed)', 'Groundnut (Peanut)', 'Redgram (Pigeonpea / Arhar)']` — **PASSED** (Rice excluded under low-water summer)
- **Case 2 (Red soil, Moderate irrigation, Kharif, 30°C):** `['Maize (Corn)', 'Chilli (Irrigated Horticulture)', 'Soybean', 'Groundnut (Peanut)']` — **PASSED**
- **Case 3 (Alluvial soil, Good water, Kharif, 1100mm):** `['Rice (Paddy)', 'Maize (Corn)', 'Groundnut (Peanut)', 'Green Gram / Black Gram (Mung/Urad Pulses)']` — **PASSED**

### C. Fertilizer Guidance (`POST /api/farm/fertilizer-guidance`, 2.0 Acres)
- **Rice (Paddy):** `Urea: 169.8 kg (3.8 bags)`, `DAP: 105.7 kg (2.1 bags)`, `MOP: 54.0 kg (1.1 bags)` — **PASSED**
- **Cotton:** `Urea: 205.0 kg (4.6 bags)`, `DAP: 105.7 kg (2.1 bags)`, `MOP: 81.0 kg (1.6 bags)` — **PASSED**
- **Chilli:** `Urea: 222.6 kg (4.9 bags)`, `DAP: 105.7 kg (2.1 bags)`, `MOP: 81.0 kg (1.6 bags)` — **PASSED**
- **Tomato:** `Urea: 226.3 kg (5.0 bags)`, `DAP: 140.9 kg (2.8 bags)`, `MOP: 108.0 kg (2.2 bags)` — **PASSED**
- **Maize:** `Urea: 187.4 kg (4.2 bags)`, `DAP: 105.7 kg (2.1 bags)`, `MOP: 54.0 kg (1.1 bags)` — **PASSED**

### D. Irrigation Advisor (`POST /api/farm/irrigation-advice`, 1.0 Acre)
- **Rice (Flood):** `6.5 mm/day (approx. 26,000 liters/day for 1.0 acre)` | `Continuous shallow water layer (2-3 cm) or AWD every 3-4 days` — **PASSED**
- **Cotton (Drip):** `2.5 mm/day (approx. 9,900 liters/day for 1.0 acre)` | `Every 2-3 days (1.5 - 2 hrs)` — **PASSED**

### E. Pest & Disease Control (`POST /api/farm/pest-control`)
- **Rice + Stem ("Dead hearts and stem holes"):** `Yellow Stem Borer (Scirpophaga incertulas)` — **PASSED**
- **Chilli + Leaves ("Leaf curling upward"):** `Chilli Thrips & Yellow Mites Complex` — **PASSED**
- **Vague Query (Tomato + Leaves, blank symptoms):** `needs_more_info=True`, `Low – Insufficient Symptoms Provided` — **PASSED**
- **Groundnut + Seeds ("Poor germination and seed rot"):** `Seed Rot & Seed-Borne Fungal Complex (Groundnut)` — **PASSED**

### F. Multilingual AI Chat Tests (`Telugu` & `Hindi`)
- **Telugu (`"వరి పంటకు ఉత్తమ ఎరువు ఏమిటి?"`):** Detected `intent=fertilizer`, `crop=rice`, retrieved `Rice_Cultivation_Manual.pdf (Page 12)`, generated Telugu-script structured response — **PASSED**
- **Hindi (`"धान की फसल के लिए सबसे अच्छा उर्वरक क्या है?"`):** Detected `intent=fertilizer`, `crop=rice`, retrieved `Rice_Cultivation_Manual.pdf (Page 12)`, generated Devanagari-script structured response — **PASSED**

### G. Document Summarization (`POST /api/farm/summarize`)
- **Cotton_Production_Technology.pdf:** Returned real indexed cotton manual summary and 2 page-cited takeaways — **PASSED**

---

## 5. Remaining Limitations & Deployment Notes

1. **Gemini API Key Empty in Local Environment (`backend/.env`):** `GEMINI_API_KEY=` is currently blank in `backend/.env`. During live runs without a key, `gemini_service.py` executes in `grounded_rag_synthesis` mode (formatting verified retrieved manual chunks in intent-specific English/Telugu/Hindi templates). When a valid `GEMINI_API_KEY` is provided in `.env`, `gemini-2.0-flash` automatically generates full natural-language prose and translates quoted manual passages cleanly.
2. **External Qdrant Service Not Running Locally:** Local Qdrant (`127.0.0.1:6333`) timed out during startup; vector retrieval seamlessly executes via SQLite/PostgreSQL chunk embeddings + NumPy cosine similarity + BM25 hybrid search.
3. **No Live Meteorological Weather API:** Irrigation schedules rely on user inputs and ICAR crop water guidelines, with an explicit disclaimer shown in UI (`weather_note`).
4. **Legacy Test Documents in `agriai.db`:** Older pytest fixture documents (e.g., `Test Soil & Cotton Guide.pdf`, `Groundnut Manual.pdf`) exist in the local `agriai.db` SQLite file and can appear as secondary low-rank citations alongside primary ICAR PDFs unless cleaned from `agriai.db`.
5. **Cloud Frontend (`vercel.json`):** Vercel hosts only the static React build; `VITE_API_URL` must be configured in Vercel environment variables pointing to a running FastAPI backend for live RAG chat in production.
