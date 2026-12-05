# AgriAI – Agricultural Knowledge Expansion & 100-Question Test Report

**Environment Verified:** Local FastAPI (`TestClient(app)`) + SQLite (`backend/agriai.db`) + HuggingFace local `sentence-transformers/all-MiniLM-L6-v2` (384-dim) + Hybrid BM25/Dense Cosine Retrieval + Vite React Production Build.  
**Generation Mode During Automated Test Run:** `grounded_rag_synthesis` (`GEMINI_API_KEY` is unconfigured in `backend/.env`, so answers are deterministically synthesized directly from retrieved verified document chunks with exact page numbers and localized headers; when `GEMINI_API_KEY` is set, the same retrieved passages and dynamic intent prompt feed `gemini-2.0-flash`).

---

## 1. Executive Summary

- **Curated Knowledge Base PDFs Created & Indexed:** **26** multi-page PDF manuals across 14 domain/regional/language categories (**122** newly indexed RAG chunks via PyMuPDF + `all-MiniLM-L6-v2` embeddings).
- **Total Completed Library Documents in `agriai.db`:** **44** (26 curated Phase-14 PDFs + 18 core agronomic documents seeded by `seed_service.py`), after removing 7 leftover test artifact documents.
- **100-Question Knowledge Test Suite (`backend/test_100_knowledge_questions.py`):** **100 / 100 PASSED (0 failed)**.
- **Grounded Answer Uniqueness:** **95 / 95 unique answers** across all 95 in-domain agricultural & multilingual questions.
- **Insufficient-Evidence / Out-of-Domain Guardrails:** **5 / 5 PASSED** (live market prices, tomorrow's hourly rainfall, impossible crops, sports trivia, and programming queries all returned `context_found=False` with zero hallucinated citations).
- **Existing Regression Test Suites:**
  - `test_ai_intelligence_audit.py` — **PASSED** (exit code 0)
  - `test_dynamic_modules.py` — **PASSED** (exit code 0)
  - Frontend production build (`npm run build`) — **PASSED** (exit code 0, `dist/assets/index-b0avJ2E9.js`, 397.27 kB)

---

## 2. Knowledge Base Organization (`knowledge_base/`)

All curated documents reside under structured topic directories and are inventoried in `knowledge_base/AGRICULTURAL_KNOWLEDGE_CATALOG.md`:

- `crop_cultivation/` — Paddy, Cotton, Chilli/Tomato/Vegetables, Maize/Groundnut/Pulses, Turmeric/Sugarcane/Soybean/Orchards (5 PDFs)
- `crop_diseases/` — Leaf yellowing/blights/deficiencies, Root rot/bacterial wilt/leaf curl/flower drop (2 PDFs)
- `pest_management/` — Cereal/Maize IPM (Stem borer, BPH, Leaf folder, FAW, Termites) & Cotton/Chilli/Oilseed sucking pest IPM (2 PDFs)
- `fertilizer_management/` — NPK/Urea/DAP/MOP schedules & Micronutrients (Zn, Fe, B, Ca, Mg) (2 PDFs)
- `soil_management/` — Soil testing/pH/land preparation & Black/Red/Sandy/Saline soil fertility (2 PDFs)
- `irrigation_management/` — Drip/Sprinkler/AWD scheduling & CRIDA drought/mulching/rainwater conservation (2 PDFs)
- `seeds_and_sowing/` — Seed testing, FIR seed treatment, nurseries & hermetic storage (1 PDF)
- `organic_farming/` — Jeevamrutham, Ghanajeevamrutham, Beejamrutham, Vermicompost, Bio-IPM, PKVY/PGS (1 PDF)
- `weather_and_climate/` — Excessive rainfall drainage, heat stress, frost protection & IMD Meghdoot/Damini advisories (1 PDF)
- `government_schemes/` — PM-KISAN, KCC, PMFBY, PMKSY, SHC, SMAM (1 PDF)
- `farm_economics/` — Cost reduction, crop budgeting/BCR, post-harvest grading, e-NAM & MSP methodology (1 PDF)
- `modern_agriculture/` — Agri-drones (DGCA SOP), IoT irrigation sensors, polyhouse/hydroponics & NDVI (1 PDF)
- `regional_agriculture/telangana/` & `regional_agriculture/andhra_pradesh/` — PJTSAU & ANGRAU regional crop advisories (2 PDFs)
- `multilingual/english/`, `multilingual/telugu/`, `multilingual/hindi/` — Troubleshooting FAQ & Telugu/Hindi extension summaries citing original ICAR/PJTSAU/MoA&FW guides (3 PDFs)

---

## 3. 100-Question Coverage Breakdown (`test_100_knowledge_questions.py`)

| Category Group | Tested | Passed | Failed | Grounded Citations Behavior |
| :--- | :---: | :---: | :---: | :--- |
| Core-15 FAQ | 15 | 15 | 0 | Verified ICAR/PJTSAU/TNAU/CRIDA PDF & page citations |
| Crop Production | 11 | 11 | 0 | Crop-specific retrieval across paddy, cotton, chilli, tomato, maize, groundnut, turmeric, sugarcane, soybean, pulses, vegetables, mango |
| Crop Diseases | 8 | 8 | 0 | Blast, anthracnose, Fusarium wilt, BLB, tikka leaf spot, blights, rhizome rot, leaf curl virus |
| Pest Management | 8 | 8 | 0 | Stem borer, BPH, pink bollworm, FAW, thrips/mites, Helicoverpa, Spodoptera, pollinator safety |
| Fertilizer Management | 7 | 7 | 0 | Split NPK, Khaira (Zn), Bt cotton NPK, Mg reddening, Ca blossom end rot, B/Fe, biofertilizers |
| Soil Science | 6 | 6 | 0 | Soil sampling, lime/gypsum reclamation, black/red soils, green manuring, residue retention |
| Irrigation | 6 | 6 | 0 | Drip fertigation, AWD, critical crop stages, sprinkler precautions, mulching, farm ponds/BBF |
| Seeds & Sowing | 5 | 5 | 0 | Rag-doll germination test, FIR seed treatment, mat/raised nursery, hermetic PICS storage, DSR |
| Organic Farming | 5 | 5 | 0 | Beejamrutham/Jeevamrutham, Ghanajeevamrutham/vermicompost, NSKE 5%, Trichogramma/NPV, PKVY 3-yr conversion |
| Weather & Climate | 5 | 5 | 0 | Heatwave protection, heavy rainfall drainage, frost protection, contingency crops, IMD Meghdoot/Damini |
| Farm Economics | 4 | 4 | 0 | BCR & crop budgeting, godown grain moisture hygiene, Agmark/e-NAM grading, FPO/CHC cost savings |
| Modern Farming | 4 | 4 | 0 | DGCA drone rules, IoT tensiometers, polyhouse crops, NDVI/LCC nitrogen management |
| Schemes & Regional | 5 | 5 | 0 | PM-KISAN/KCC, PMFBY, PJTSAU Telangana, ANGRAU Andhra Pradesh, PMKSY/SMAM |
| Multilingual Telugu | 3 | 3 | 0 | Rice fertilizer, rice stem borer, cotton drip & pests (`పత్తి`, Telugu UI headers + ICAR/PJTSAU citations) |
| Multilingual Hindi | 3 | 3 | 0 | Paddy fertilizer, paddy stem borer, cotton soil & irrigation (`धान`, `कपास`, Hindi UI headers + ICAR Hindi/English citations) |
| Out-of-Domain Guardrail | 5 | 5 | 0 | Honestly returned insufficient-context guidance with `sources=[]` and `context_found=False` |
| **Total** | **100** | **100** | **0** | **95 / 95 unique grounded answers + 5 honest declines** |

---

## 4. Sample Core-15, Multilingual & Guardrail Query Results

1. **Q1:** *"Why are my paddy leaves turning yellow?"* -> Intent: `general_agriculture`, Crop: `rice`, Top Source: `ICAR_Leaf_Yellowing_Deficiencies_and_Blights.pdf (Page 1)`
2. **Q4:** *"Which crops are suitable for black soil?"* -> Intent: `soil_management`, Top Source: `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf (Page 1)`
3. **Q6:** *"What causes flower dropping in chilli?"* -> Intent: `general_agriculture`, Crop: `chilli`, Top Source: `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf (Page 2)`
4. **Q10:** *"How can I reduce cultivation costs?"* -> Intent: `farm_economics`, Top Source: `ICAR_Farm_Budgeting_Cost_Reduction_PostHarvest.pdf (Page 1)`
5. **Q15:** *"Which government schemes are available for farmers in Telangana?"* -> Intent: `government_schemes`, Top Source: `PJTSAU_Telangana_Crop_Advisory_and_Rythu_Bharosa.pdf (Page 2)`
6. **Q92 (Telugu):** *"పత్తి పంటకు డ్రిప్ నీటిపారుదల మరియు తెగుళ్ల నివారణ వివరించండి"* -> Intent: `irrigation`, Crop: `cotton` (`పత్తి (Cotton)`), Top Source: `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf (Page 1)`
7. **Q95 (Hindi):** *"कपास में सिंचाई और मिट्टी की उर्वरता कैसे सुधारें?"* -> Intent: `soil_management`, Crop: `cotton` (`कपास (Cotton)`), Top Source: `ICAR_Kisan_Salahkar_Hindi_Margdarshika.pdf (Page 1)`
8. **Q96 (Live Telemetry Guardrail):** *"What is today's live tomato mandi price per quintal in Hyderabad?"* -> `context_found=False`, `sources=[]` (honest insufficient-context response)
9. **Q97 (Live Weather Guardrail):** *"What will tomorrow's exact hourly rainfall be in Warangal at 3 PM?"* -> `context_found=False`, `sources=[]` (honest insufficient-context response)

---

## 5. Document Library & Backend Upgrades Verified

- **`GET /api/documents/library`** verified returning all **44** documents, with live backend filters working for `category`, `crop`, `topic`, `language`, `publisher`, and `search`.
- **`GET /api/documents/{document_id}/preview`** verified returning full document metadata and indexed `document_chunks`.
- **`GET /api/documents/{document_id}/file`** verified serving real `%PDF-` binary streams from disk.
- **RAG & Intent Improvements:**
  - Fixed Indic word-start matching in `backend/app/services/intent_detection.py` so Telugu verbs like `"వివరించండి"` do not false-match `"వరి"` (`rice`).
  - Enabled Indic script tokenization (`[\u0900-\u097F\u0C00-\u0C7F]{2,}`), multilingual `CROP_SYNONYMS` matching, out-of-domain noise gating, and native-language affinity boosting in `backend/app/services/hybrid_search.py`.
  - Localized crop header display in `backend/app/services/context_builder.py` and added live-telemetry regex gating in `backend/app/services/rag.py`.
  - Synced `src/App.jsx` -> `frontend/src/App.jsx` with the Document Library filters, publisher/source metadata badges, chunk/PDF preview modal, and reprocess action.
