# AgriAI – Authentication & Registration Fix Report

## 1. Root Causes Identified Before Fix

An inspection across `src/App.jsx`, `src/index.css`, `vercel.json`, `backend/app/api/auth.py`, `backend/app/services/auth_service.py`, `backend/app/schemas/auth.py`, `backend/app/api/deps.py`, and `backend/app/main.py` identified the following concrete defects:

1. **Dummy Frontend Login & Registration Modal (`src/App.jsx`):**
   - The Sign In dialog rendered uncontrolled inputs with hardcoded `defaultValue="ramesh.kumar@smartfarming.org"` and `defaultValue="••••••••"`; clicking **Sign In** closed the dialog and displayed a fake toast without calling `POST /api/auth/login`.
   - The Registration dialog lacked **Email**, **Password**, **Confirm Password**, and **Village** fields and closed with a mock `"Account created successfully!"` toast without calling `POST /api/auth/register`.
2. **Client-Side Persona Switcher Bypass (`src/App.jsx`):**
   - The profile menu initialized `user` to a hardcoded `Ramesh Kumar` object and exposed an unauthenticated **Active Role Switcher** allowing anyone to switch the UI to **Expert** or **Admin** without backend JWT credentials.
   - No `localStorage` token restore (`GET /api/auth/me`) or 401 expiry interceptor existed, so refreshing lost authentication state.
3. **Production Vercel SPA Rewrite Conflict (`vercel.json` & `frontend/vercel.json`):**
   - Live probing of `https://krishiguide-axn8.vercel.app/api/health` returned `HTTP 200` with `text/html` (`index.html`), because `"source": "/(.*)"` rewrote `/api/*` paths to the SPA shell when `VITE_API_URL` pointed to `/api`.
4. **Backend Validation & Exception Handler Crash (`backend/app/main.py`, `schemas/auth.py`, `services/auth_service.py`):**
   - `@model_validator` `ValueError` objects inside Pydantic v2's `exc.errors()[0]["ctx"]["error"]` caused `validation_exception_handler` in `main.py` to throw `TypeError: Object of type ValueError is not JSON serializable` (turning `422` registration/login validation errors into HTTP `500` responses).
   - Public farmer registration lacked `confirm_password`, `state`, `district`, `village`, `preferred_language`, strong password rules, duplicate mobile checks, automatic `FarmProfile` creation, login brute-force rate limiting, `/api/auth/logout`, and HttpOnly cookie fallback verification.
5. **Form Input Width Alignment (`src/index.css`):**
   - `.form-control` lacked explicit `width: 100%`, and modals lacked responsive `.auth-modal-signin` / `.auth-modal-register` sizing rules.

---

## 2. Implemented Fixes Across Frontend, Backend & Config

### A. Sign In Modal Redesign & Full 9-Field Farmer Registration (`src/App.jsx`, `src/index.css`, `frontend/src/*`)
- **Centered Sign In Modal (Matching 3rd Reference Design):**
  - Clean white modal (`max-width: 420px`, `border-radius: 18px`, blurred backdrop).
  - Vertical stack: **Sign In** heading -> **Email** label above full-width input -> **Password** label above full-width input -> full-width green **Sign In** button (disabled while `authLoading` with loading label) -> centered **Register a farmer account** link -> centered **Close** button.
- **Complete 9-Field Farmer Registration:**
  - Captures & validates **Full Name**, **Email Address**, **Mobile Number**, **Password**, **Confirm Password**, **State**, **District**, **Village**, and **Preferred Language** (`English` / `Telugu` / `Hindi`).
  - Enforces public registration strictly to the `farmer` role (no client role escalation selector), creates real `User` + `FarmProfile` rows in `agriai.db`, and redirects cleanly to the Farmer Dashboard upon success.
- **Real JWT Persistence, Session Restore & Safe Logout:**
  - Initializes safely as `Guest` when unauthenticated; restores real sessions via `GET /api/auth/me` on page load (`localStorage` bearer token + `withCredentials: true` HttpOnly cookie support).
  - Handles expired `401` sessions cleanly via Axios interceptor, prevents raw stack traces in UI errors (parsing FastAPI `error.message` / validation details and HTML SPA-fallback warnings), and provides real `Sign Out` (`POST /api/auth/logout`).
  - Removed insecure unauthenticated persona switcher; Expert and Admin consoles open strictly when authenticated backend accounts with role `expert` or `admin` sign in.

### B. Backend Auth, Validation, Rate Limiting & Cookie Security
- **`backend/app/schemas/auth.py`:** Enforced strong password validation (`>= 8` chars + letter + digit), `confirm_password` match validation, Indian/international mobile digit validation, and normalized `preferred_language` (`English` / `Telugu` / `Hindi`). Enriched `UserResponse` with `state`, `district`, `village`, `preferred_language`, `farm_size`, and `soil_type`.
- **`backend/app/services/auth_service.py`:** Added duplicate mobile check (normalizing `+91` and spaces), automatic `FarmProfile` row creation at registration, `serialize_user_with_profile()`, per-IP/email login brute-force rate limiting (`15` failed attempts/min -> `429 Too Many Requests`), and `logout_user` audit logging.
- **`backend/app/api/auth.py` & `backend/app/api/deps.py`:** Added `HttpOnly` cookie issuance (`agriai_access_token`) alongside Bearer JWT tokens, dual-mode token extraction in `get_current_user` / `get_optional_current_user`, and `POST /api/auth/logout`.
- **`backend/app/main.py`:** Fixed `validation_exception_handler` to sanitize `Exception` instances in `ctx` via `jsonable_encoder`, returning clean `422` JSON messages instead of HTTP `500`.
- **`vercel.json` & `frontend/vercel.json`:** Updated SPA rewrite rule from `"/(.*)"` to `"/((?!api/).*)"` so `/api/*` requests are never masked by `index.html`.

---

## 3. Mandatory Verification Results (Post-Edit Runs)

| Verification Suite | Cases Verified | Outcome |
| :--- | :--- | :--- |
| **`backend/test_phase17_auth.py`** | 9-field farmer registration (`201`), bcrypt hash + `FarmProfile` DB persistence, duplicate email (`400`), duplicate mobile (`400`), invalid mobile (`422`), weak password (`422`), mismatch (`422`), role escalation (`403`), registered + seeded Farmer/Expert/Admin logins (`200`), wrong pwd/unregistered (`401`), bad email/empty pwd (`422`), brute-force rate limit (`429`), strict RBAC isolation (`401`/`403`), Bearer refresh (`200`), expired JWT (`401`), HttpOnly cookie session & logout invalidation (`200` -> `401`), Vercel CORS preflight (`https://krishiguide-axn8.vercel.app`) | **PASS (All checks passed, exit 0)** |
| **`pytest tests/test_phase3.py -v`** | All 7 backend Phase 3 auth & RBAC regression tests | **7 / 7 PASSED (exit 0)** |
| **`backend/test_ai_intelligence_audit.py`** | Dynamic AI intent/crop/RAG verification | **PASS (exit 0)** |
| **`backend/test_dynamic_modules.py`** | Crop, Fertilizer, Irrigation, Pest & Document Library modules | **PASS (exit 0)** |
| **`npm run build`** (`krishiguide` & `krishiguide/frontend`) | Production Vite builds with synced `App.jsx` & `index.css` | **PASS (`5.42s` root / `3.13s` frontend)** |

---

## 4. Remaining Production Deployment Limitations
- **Hosted Vercel + Render Redeploy Pending:** Probing `https://krishiguide-axn8.vercel.app/api/health` confirmed that the currently deployed public Vercel site has **not yet been redeployed** with these workspace changes and lacks a live `VITE_API_URL` pointing to a deployed FastAPI backend (so remote Vercel `/api/*` still returns the previous SPA `index.html`).
- **Next Deployment Step for User:** Push the updated repository to GitHub/Vercel, redeploy the FastAPI backend (`krishiguide/backend` on Render with `CORS_ORIGINS` including `https://krishiguide-axn8.vercel.app` and `ENVIRONMENT=production`), and set `VITE_API_URL=https://<your-render-backend>.onrender.com/api` in Vercel Environment Variables before triggering the Vercel redeploy.
