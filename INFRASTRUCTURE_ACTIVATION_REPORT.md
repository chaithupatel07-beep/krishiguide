# AgriAI – Infrastructure & Gemini API Activation Report (Phase 16)

## 1. Real-Time Service Status Summary

> Verification runs executed after final configuration edits against live Google Gemini API, Open-Meteo Weather API, Qdrant Vector DB, BM25 Hybrid Retrieval, and React Vite build.

| Service Component | Operational Status | Verified Implementation / Mode | Notes & Failover Behavior |
| :--- | :---: | :--- | :--- |
| **Google Gemini Developer API** (`google-genai 2.34.0`) | **ACTIVE** | Configured primary `gemini-3.6-flash` + automatic failover to `gemini-flash-lite-latest` / `gemini-3.5-flash-lite` (`temperature=0.4`, `max_output_tokens=2048`) | Requested `gemini-2.0-flash` was checked first and returned HTTP `404 NOT_FOUND` (deprecated on API). `gemini-2.5-flash` also returned `404 NOT_FOUND`. Activated `gemini-3.6-flash` (and `gemini-flash-lite-latest` backup) after live latency & Telugu/Hindi verification. |
| **Grounded RAG Synthesis Fallback** | **ACTIVE** | Intent-structured extraction (`ICAR-RAG-Grounded-Synthesis`) | Automatically activates on network loss, API error, or rate limit while preserving all document citations and reporting `connected: false` honestly via `/api/system/status`. |
| **Qdrant Vector Database** (`qdrant-client 1.20.0`) | **ACTIVE** | Persistent embedded Qdrant (`qdrant_local_persistent` at `backend/qdrant_storage`, collection `agriai_docs`, **183** indexed vectors) | Remote `127.0.0.1:6333` Qdrant daemon timed out (no standalone Docker/Qdrant binary running on host); persistent disk-backed Qdrant storage automatically synchronized all `183` DB chunks at startup (`Cosine`, `dim=384`). |
| **BM25 + Dense Hybrid Retrieval** | **ACTIVE** | `VectorSearchService` + `HybridSearchService` (`0.65` dense + `0.35` BM25) | Evaluates Qdrant dense candidates + SQLite `document_chunks` lexical BM25 scores and crop/topic filtering + out-of-domain multi-token guardrails. |
| **Weather API & Weather-Aware Irrigation** | **ACTIVE** | Live **Open-Meteo** API (`https://api.open-meteo.com/v1/forecast`) | Verified `200 OK` across Hyderabad, Warangal, and Guntur (`temperature`, `condition`, 3-day rainfall sum, `et0_mm_day`). Feeds directly into `POST /api/irrigation/schedule` and `GET /api/farm/weather` with explicit `"offline_seasonal_baseline"` fallback when unreachable. |
| **React Frontend Status Integration** | **BUILT & SYNCED** | `src/App.jsx` -> `frontend/src/App.jsx` (`npm run build` passed in `5.18s`) | Polls `GET /api/system/status`, shows truthful `GEMINI ACTIVE` vs `FALLBACK: Grounded RAG Synthesis` badges, `QDRANT (183 vectors)`, live/offline Weather status badge, and per-message generation badge (`Gemini Live` vs `Grounded RAG Synthesis Fallback`). |

---

## 2. Gemini Model Availability Audit (Actual API Probe Results)

Before activating Gemini in `backend/.env` and `backend/app/core/config.py`, all target models were probed against the rotated API key (key loaded exclusively from `backend/.env`; never logged or exposed to frontend):

| Model Probed | Live API Probe Outcome | Observed Latency / Error | Action Taken |
| :--- | :--- | :--- | :--- |
| `gemini-2.0-flash` | **FAILED (`404 NOT_FOUND`)** | `"This model models/gemini-2.0-flash is no longer available."` | Not activated as runtime model; mapped failover chain cleanly. |
| `gemini-2.5-flash` | **FAILED (`404 NOT_FOUND`)** | `"This model models/gemini-2.5-flash is no longer available to new users."` | Skipped. |
| `gemini-3.8-flash` | **TRANSIENT `503 UNAVAILABLE`** | High-demand temporary 503 during initial probe (`3.31s`). | Left out of primary path. |
| `gemini-3.7-flash` | **TRANSIENT `503 UNAVAILABLE`** | High-demand temporary 503 during probe (`4.96s`). | Skipped. |
| `gemini-flash-latest` | **PASSED (`200 OK`)** | Responded (`200.09s` on full prompt test; too slow for 15s SLA). | Avoided as primary. |
| **`gemini-3.6-flash`** | **PASSED (`200 OK`)** | Responded cleanly in `4.17s` with accurate Telugu output. | **Activated as primary `GEMINI_MODEL=gemini-3.6-flash`**. |
| **`gemini-flash-lite-latest`** | **PASSED (`200 OK`)** | Responded cleanly in `4.16s` with accurate Telugu output. | **Activated as instant failover candidate in `GeminiService`**. |
| `gemini-3.5-flash-lite` | **PASSED (`200 OK`)** | Responded cleanly in `9.12s`. | Kept as secondary failover candidate. |

---

## 3. Gemini Live RAG Connectivity Test Results (`test_phase16_infrastructure.py`)

### A. 6 Core Domain Questions (English) — All 6 Returned `generation_mode: "gemini_llm"` with Unique Grounded Answers & Real PDF Citations
| # | Category / Crop | Runtime Model Used | Verified PDF Citations Returned | Follow-up Chips | Distinctness & Status |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | Paddy Fertilizer (Urea, DAP, MOP) | `gemini-flash-lite-latest` | `Rice_Cultivation_Manual.pdf (Page 12)`, `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf (Page 1, Page 2)` | 3 | **PASS** (`2,440` chars, unique) |
| 2 | Cotton Pest (Pink Bollworm & Whitefly) | `gemini-flash-lite-latest` | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf (Page 1, Page 2)`, `Cotton_Production_Technology.pdf (Page 21)` | 3 | **PASS** (`2,440` chars, unique) |
| 3 | Chilli Disease (Leaf Curl Virus & Thrips) | `gemini-3.6-flash` | `Chilli_Crop_Management.pdf (Page 14, Page 31)`, `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf (Page 1, Page 2)` | 3 | **PASS** (`2,075` chars, unique) |
| 4 | Groundnut Irrigation (Critical Stages) | `gemini-3.6-flash` | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf (Page 2)`, `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf (Page 1)` | 3 | **PASS** (`1,431` chars, unique) |
| 5 | Soil Management (Organic Carbon & pH) | `gemini-flash-lite-latest` | `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf (Page 2)`, `Soil_Health_Guide.pdf (Page 8, Page 12)`, `MoAFW_Soil_Testing_pH_and_Land_Preparation.pdf (Page 2)` | 3 | **PASS** (`2,590` chars, unique) |
| 6 | Government Schemes (PM-KISAN & PMFBY) | `gemini-flash-lite-latest` | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf (Page 1, Page 2)`, `PJTSAU_Telangana_Crop_Advisory_and_Rythu_Bharosa.pdf (Page 2)`, `Government_Schemes.pdf (Page 4)` | 3 | **PASS** (`2,469` chars, unique) |

### B. Multilingual Live Gemini Generation (Telugu & Hindi)
- **Telugu (`వరి పంటకు యూరియా...`)**: `generation_mode: "gemini_llm"` (`gemini-flash-lite-latest`), valid Telugu script generated alongside citations (`Rice_Cultivation_Manual.pdf p.12`, `PJTSAU_Rythu_Margadarshi_Telugu_Guide.pdf p.1`, `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf p.1`) — **PASS**.
- **Hindi (`गेहूं की फसल में पहली CRI सिंचाई...`)**: `generation_mode: "gemini_llm"` (`gemini-3.6-flash`), valid Devanagari script generated alongside citations (`ICAR_Kisan_Salahkar_Hindi_Margdarshika.pdf p.1, p.2`, `Wheat_Cultivation_Practices.pdf p.10`, `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf p.2`) — **PASS**.

### C. Fail-Safe Fallback & Honest Status Verification
- **Simulated Gemini Disconnection (`test_phase16_infrastructure.py`):** Setting `gemini_service.client = None` triggered clean automatic fallback to `generation_mode: "grounded_rag_synthesis"` (`ICAR-RAG-Grounded-Synthesis`), preserved all `3` verified PDF citations, and updated `GET /api/system/status` to `"connected": false` — **PASS**.
- **Offline Sandbox Execution:** When running without external network (`task-4673`), `/api/system/status` honestly returned `"status": "fallback"`, `"connected": false`, `"last_error": "ConnectError: connectivity check failed"` and weather `"status": "offline_fallback"`, while Qdrant local storage (`183` vectors) and BM25 remained **ACTIVE**.

---

## 4. Live Weather & Weather-Based Irrigation Test Results
Observed telemetry and irrigation scheduling output via `GET /api/farm/weather` and `POST /api/irrigation/schedule`:

| District | Live Temperature & Condition | 3-Day Rain Forecast | Reference `ET0` | Computed Drip / Sprinkler Need | Weather Integration Status |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Hyderabad** | `24.0°C`, Mainly Clear | `0.0 mm` | `3.42 mm/day` | Groundnut (`2.0 ac`): `2.1 mm/day` (`16,500 L/day`) | `open_meteo_live` (**PASS**) |
| **Warangal** | `23.1°C`, Clear Sky | `0.0 mm` | `3.58 mm/day` | Cotton (`2.0 ac`): `3.1 mm/day` (`25,200 L/day`) | `open_meteo_live` (**PASS**) |
| **Guntur** | `24.3°C`, Overcast | `0.1 mm` | `3.43 mm/day` | Chilli (`2.0 ac`): `2.2 mm/day` (`17,600 L/day`) | `open_meteo_live` (**PASS**) |

---

## 5. Security & Configuration Hygiene Checklist
- `GEMINI_API_KEY` stored exclusively in gitignored `backend/.env` (never committed, hardcoded in Python/React, or printed in logs/reports).
- `.gitignore` verified to ignore `backend/.env`, `*.env`, and `qdrant_storage/`.
- `backend/.env.example` updated with placeholder `GEMINI_API_KEY=your_gemini_api_key_here`.

---

## 6. Post-Edit Verification Runs Executed
| Check / Test Suite | Execution Environment | Result |
| :--- | :--- | :--- |
| `backend/test_phase16_infrastructure.py` | Live Network (`BypassSandbox: true`) | **PASS (exit 0)** — Live Gemini (6 EN + TE + HI), Fallback test, Qdrant `183` vectors, Live Weather + Irrigation all verified |
| `backend/test_ai_intelligence_audit.py` | Standard Sandbox (offline fallback) | **PASS (exit 0)** |
| `backend/test_dynamic_modules.py` | Standard Sandbox (offline fallback) | **PASS (exit 0)** |
| `backend/test_phase15_qa_bank.py` | Standard Sandbox (offline fallback) | **PASS (exit 0)** — `315` Q&As, `945` pairs, `32/32` KB RAG, `12/12` Out-of-bank RAG, `2/2` Guardrails |
| `npm run build` (`src/App.jsx` -> `frontend/src/App.jsx`) | Local Workspace | **PASS (`vite v6.4.5` built in `5.18s`)** |
