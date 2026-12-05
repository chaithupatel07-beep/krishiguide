import json
import logging
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path

logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
logging.getLogger("sqlalchemy.engine.Engine").setLevel(logging.WARNING)

BACKEND_DIR = Path(__file__).resolve().parent
ROOT_DIR = BACKEND_DIR.parent
sys.path.insert(0, str(BACKEND_DIR))

from fastapi.testclient import TestClient
from app.main import app
from app.core.security import create_access_token, verify_password
from app.services.auth_service import clear_auth_rate_limits, LOGIN_MAX_ATTEMPTS_PER_MIN


def run_auth_suite():
    clear_auth_rate_limits()
    ts = int(datetime.now().timestamp() * 1000)
    reg_email = f"phase17_farmer_{ts}@smartfarming.org"
    reg_phone = f"98{ts % 100000000:08d}"
    reg_pwd = "FarmerPass2026"

    metrics = {
        "registration_tests": {},
        "login_tests": {},
        "role_rbac_tests": {},
        "session_cookie_refresh_logout_tests": {},
        "cors_and_hygiene_tests": {},
    }

    with TestClient(app) as client:
        # ------------------------------------------------------------------
        # 1. REGISTRATION TESTS
        # ------------------------------------------------------------------
        # 1a. Complete 9-field farmer registration
        r_ok = client.post("/api/auth/register", json={
            "full_name": "Kiran Kumar Reddy",
            "email": reg_email,
            "phone_number": reg_phone,
            "password": reg_pwd,
            "confirm_password": reg_pwd,
            "state": "Telangana",
            "district": "Warangal",
            "village": "Hanamkonda",
            "preferred_language": "Telugu",
        })
        assert r_ok.status_code == 201, f"Registration failed: {r_ok.text}"
        reg_body = r_ok.json()
        assert reg_body["email"] == reg_email
        assert reg_body["role"] == "farmer"
        assert reg_body["state"] == "Telangana"
        assert reg_body["district"] == "Warangal"
        assert reg_body["village"] == "Hanamkonda"
        assert reg_body["preferred_language"] == "Telugu"
        assert reg_body["access_token"]
        assert "agriai_access_token" in r_ok.cookies

        # Confirm password is hashed with bcrypt in DB (never plaintext) & FarmProfile created
        conn = sqlite3.connect(str(BACKEND_DIR / "agriai.db"))
        row = conn.execute("SELECT hashed_password, role FROM users WHERE id=?", (reg_body["id"],)).fetchone()
        prof_row = conn.execute(
            "SELECT district, village, preferred_language FROM farm_profiles WHERE user_id=?",
            (reg_body["id"],),
        ).fetchone()
        conn.close()
        assert row and row[0] != reg_pwd and row[0].startswith("$2"), "Password not bcrypt hashed!"
        assert verify_password(reg_pwd, row[0])
        assert prof_row == ("Warangal", "Hanamkonda", "Telugu")

        # 1b. Duplicate email rejected (400)
        r_dup_email = client.post("/api/auth/register", json={
            "full_name": "Another User",
            "email": reg_email.upper(),
            "phone_number": "9988776655",
            "password": reg_pwd,
            "confirm_password": reg_pwd,
        })
        assert r_dup_email.status_code == 400

        # 1c. Duplicate mobile number rejected even with +91 formatting (400)
        r_dup_phone = client.post("/api/auth/register", json={
            "full_name": "Phone Dup",
            "email": f"dupphone_{ts}@smartfarming.org",
            "phone_number": f"+91 {reg_phone[:5]} {reg_phone[5:]}",
            "password": reg_pwd,
            "confirm_password": reg_pwd,
        })
        assert r_dup_phone.status_code == 400

        # 1d. Invalid mobile rejected (422)
        r_bad_phone = client.post("/api/auth/register", json={
            "full_name": "Bad Phone",
            "email": f"badphone_{ts}@smartfarming.org",
            "phone_number": "12345",
            "password": reg_pwd,
            "confirm_password": reg_pwd,
        })
        assert r_bad_phone.status_code == 422

        # 1e. Weak password rejected (422)
        r_weak = client.post("/api/auth/register", json={
            "full_name": "Weak Pass",
            "email": f"weak_{ts}@smartfarming.org",
            "phone_number": "9876501234",
            "password": "password",
            "confirm_password": "password",
        })
        assert r_weak.status_code == 422

        # 1f. Confirm password mismatch rejected (422)
        r_mismatch = client.post("/api/auth/register", json={
            "full_name": "Mismatch",
            "email": f"mismatch_{ts}@smartfarming.org",
            "phone_number": "9876501235",
            "password": reg_pwd,
            "confirm_password": "DifferentPass99",
        })
        assert r_mismatch.status_code == 422

        # 1g. Privilege escalation (role=admin / role=expert) rejected (403)
        for bad_role in ("admin", "expert"):
            r_esc = client.post("/api/auth/register", json={
                "full_name": "Privilege Escalator",
                "email": f"esc_{bad_role}_{ts}@smartfarming.org",
                "password": reg_pwd,
                "confirm_password": reg_pwd,
                "role": bad_role,
            })
            assert r_esc.status_code == 403

        metrics["registration_tests"] = {
            "complete_farmer_9_fields_201": True,
            "bcrypt_hash_and_farm_profile_saved": True,
            "duplicate_email_400": True,
            "duplicate_mobile_400": True,
            "invalid_mobile_422": True,
            "weak_password_422": True,
            "password_mismatch_422": True,
            "role_escalation_403": True,
        }

        # ------------------------------------------------------------------
        # 2. LOGIN TESTS
        # ------------------------------------------------------------------
        clear_auth_rate_limits()
        # 2a. Newly registered farmer login
        l_new = client.post("/api/auth/login", json={"email": reg_email, "password": reg_pwd})
        assert l_new.status_code == 200
        l_new_data = l_new.json()
        assert l_new_data["access_token"]
        assert l_new_data["user"]["role"] == "farmer"
        assert l_new_data["user"]["village"] == "Hanamkonda"

        # 2b. Seeded Farmer, Expert, and Admin login
        l_farmer = client.post("/api/auth/login", json={"email": "ramesh.kumar@smartfarming.org", "password": "farmer123"})
        assert l_farmer.status_code == 200 and l_farmer.json()["user"]["role"] == "farmer"
        farmer_tok = l_farmer.json()["access_token"]

        l_expert = client.post("/api/auth/login", json={"email": "expert@smartfarming.org", "password": "expert123"})
        assert l_expert.status_code == 200 and l_expert.json()["user"]["role"] == "expert"
        expert_tok = l_expert.json()["access_token"]

        l_admin = client.post("/api/auth/login", json={"email": "admin@smartfarming.org", "password": "admin123"})
        assert l_admin.status_code == 200 and l_admin.json()["user"]["role"] == "admin"
        admin_tok = l_admin.json()["access_token"]

        # 2c. Wrong password -> 401
        l_bad_pwd = client.post("/api/auth/login", json={"email": reg_email, "password": "WrongPassword1"})
        assert l_bad_pwd.status_code == 401

        # 2d. Unregistered email -> 401
        l_unreg = client.post("/api/auth/login", json={"email": f"nobody_{ts}@smartfarming.org", "password": reg_pwd})
        assert l_unreg.status_code == 401

        # 2e. Invalid email / empty password -> 422
        assert client.post("/api/auth/login", json={"email": "not-an-email", "password": reg_pwd}).status_code == 422
        assert client.post("/api/auth/login", json={"email": reg_email, "password": ""}).status_code == 422

        # 2f. Login brute-force rate limit -> 429
        clear_auth_rate_limits()
        rl_email = f"ratelimit_{ts}@smartfarming.org"
        for _ in range(LOGIN_MAX_ATTEMPTS_PER_MIN):
            client.post("/api/auth/login", json={"email": rl_email, "password": "wrong"})
        r_rl = client.post("/api/auth/login", json={"email": rl_email, "password": "wrong"})
        assert r_rl.status_code == 429
        clear_auth_rate_limits()

        metrics["login_tests"] = {
            "registered_farmer_login_200": True,
            "seeded_farmer_expert_admin_login_200": True,
            "incorrect_password_401": True,
            "unregistered_email_401": True,
            "invalid_email_empty_pwd_422": True,
            "rate_limit_429": True,
        }

        # ------------------------------------------------------------------
        # 3. ROLE-BASED ACCESS CONTROL (RBAC) TESTS
        # ------------------------------------------------------------------
        client.cookies.clear()
        # Unauthenticated blocked (401)
        assert client.get("/api/auth/me").status_code == 401
        assert client.get("/api/farm/profile").status_code == 401
        assert client.get("/api/admin/dashboard").status_code == 401
        assert client.get("/api/expert/cases").status_code == 401

        # Farmer permitted on Farmer profile; blocked (403) on Admin & Expert endpoints
        assert client.get("/api/farm/profile", headers={"Authorization": f"Bearer {farmer_tok}"}).status_code == 200
        assert client.get("/api/admin/dashboard", headers={"Authorization": f"Bearer {farmer_tok}"}).status_code == 403
        assert client.get("/api/expert/cases", headers={"Authorization": f"Bearer {farmer_tok}"}).status_code == 403

        # Expert permitted on Expert cases; blocked (403) on Admin dashboard
        assert client.get("/api/expert/cases", headers={"Authorization": f"Bearer {expert_tok}"}).status_code == 200
        assert client.get("/api/admin/dashboard", headers={"Authorization": f"Bearer {expert_tok}"}).status_code == 403

        # Admin permitted on Admin dashboard
        assert client.get("/api/admin/dashboard", headers={"Authorization": f"Bearer {admin_tok}"}).status_code == 200

        metrics["role_rbac_tests"] = {
            "unauthenticated_rejected_401": True,
            "farmer_role_isolation_verified": True,
            "expert_role_isolation_verified": True,
            "admin_access_verified": True,
        }

        # ------------------------------------------------------------------
        # 4. SESSION PERSISTENCE, COOKIE, EXPIRATION & LOGOUT TESTS
        # ------------------------------------------------------------------
        # Page refresh simulation via Bearer header
        me_bearer = client.get("/api/auth/me", headers={"Authorization": f"Bearer {l_new_data['access_token']}"})
        assert me_bearer.status_code == 200 and me_bearer.json()["email"] == reg_email

        # Expired token -> 401
        expired_tok = create_access_token(subject=reg_body["id"], role="farmer", expires_delta=timedelta(seconds=-30))
        assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {expired_tok}"}).status_code == 401

        # HttpOnly cookie session login -> refresh -> logout
        client.cookies.clear()
        c_login = client.post("/api/auth/login", json={"email": reg_email, "password": reg_pwd})
        assert c_login.status_code == 200
        assert client.get("/api/auth/me").status_code == 200  # Cookie authenticates without Bearer header!

        c_logout = client.post("/api/auth/logout")
        assert c_logout.status_code == 200 and c_logout.json()["success"] is True
        assert client.get("/api/auth/me").status_code == 401  # Cleared cookie no longer authenticates!

        metrics["session_cookie_refresh_logout_tests"] = {
            "bearer_refresh_200": True,
            "expired_token_401": True,
            "httponly_cookie_session_200": True,
            "logout_clears_cookie_401": True,
        }

        # ------------------------------------------------------------------
        # 5. CORS, VERCEL REWRITE & SECURITY HYGIENE TESTS
        # ------------------------------------------------------------------
        cors_res = client.options(
            "/api/auth/login",
            headers={
                "Origin": "https://krishiguide-axn8.vercel.app",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "Content-Type,Authorization",
            },
        )
        assert cors_res.status_code in (200, 204)
        assert cors_res.headers.get("access-control-allow-origin") == "https://krishiguide-axn8.vercel.app"
        assert cors_res.headers.get("access-control-allow-credentials") == "true"

        vercel_cfg = json.loads((ROOT_DIR / "vercel.json").read_text(encoding="utf-8"))
        rewrite_sources = [r["source"] for r in vercel_cfg["rewrites"]]
        assert "/api/:path*" in rewrite_sources and "/((?!api/).*)" in rewrite_sources

        fe_src = (ROOT_DIR / "src" / "App.jsx").read_text(encoding="utf-8")
        assert 'defaultValue="••••••••"' not in fe_src
        assert "Signed in as Ramesh Kumar (Farmer)" not in fe_src
        assert "Active Role Switcher" not in fe_src

        metrics["cors_and_hygiene_tests"] = {
            "vercel_cors_preflight_passed": True,
            "vercel_rewrite_excludes_api": True,
            "dummy_auth_removed_from_frontend": True,
        }

    out_path = Path(
        r"C:\Users\chait\.gemini\antigravity\brain\5bb16a31-2b97-4529-b85c-566e06b39250\scratch\phase17_auth_metrics.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print("PHASE 17 COMPLETE AUTHENTICATION, RBAC & SECURITY SUITE: ALL PASSED!")


if __name__ == "__main__":
    run_auth_suite()
