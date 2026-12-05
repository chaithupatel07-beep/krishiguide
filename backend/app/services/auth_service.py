import time
from collections import defaultdict
from decimal import Decimal
from typing import Optional, Dict, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from fastapi import HTTPException, status

from app.models.user import User
from app.models.farm_profile import FarmProfile
from app.models.audit import AuditLog
from app.schemas.auth import (
    UserRegisterRequest,
    UserLoginRequest,
    TokenResponse,
    UserResponse,
    normalize_phone_digits,
)
from app.core.security import hash_password, verify_password, create_access_token
from app.core.config import settings
from app.core.logging import logger

# Rate limiter for failed authentication attempts (keyed by IP or email)
_FAILED_LOGIN_ATTEMPTS: Dict[str, List[float]] = defaultdict(list)
LOGIN_MAX_ATTEMPTS_PER_MIN = 15


def clear_auth_rate_limits() -> None:
    """Clears in-memory auth attempt counters cleanly (used in test harnesses)."""
    _FAILED_LOGIN_ATTEMPTS.clear()


def _check_login_rate_limit(key: str) -> None:
    now = time.time()
    recent = [ts for ts in _FAILED_LOGIN_ATTEMPTS[key] if (now - ts) < 60.0]
    _FAILED_LOGIN_ATTEMPTS[key] = recent
    if len(recent) >= LOGIN_MAX_ATTEMPTS_PER_MIN:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many failed login attempts. Please wait one minute and try again.",
        )


def _record_failed_login(key: str) -> None:
    _FAILED_LOGIN_ATTEMPTS[key].append(time.time())


class AuthService:
    @staticmethod
    async def serialize_user_with_profile(
        db: AsyncSession,
        user: User,
        access_token: Optional[str] = None,
        expires_in: Optional[int] = None,
    ) -> UserResponse:
        """Builds a complete UserResponse enriched with FarmProfile location & language."""
        prof = (
            await db.execute(select(FarmProfile).where(FarmProfile.user_id == user.id))
        ).scalars().first()

        state_val: Optional[str] = None
        district_val: Optional[str] = None
        village_val: Optional[str] = None
        lang_val: str = "English"
        farm_size_val: Optional[float] = None
        soil_type_val: Optional[str] = None

        if prof:
            loc = (prof.farm_location or "").strip()
            district_val = prof.district
            village_val = prof.village
            lang_val = prof.preferred_language or "English"
            farm_size_val = float(prof.farm_size) if prof.farm_size is not None else None
            soil_type_val = prof.soil_type
            # Extract state smoothly from comma-separated location if stored as "Village, District, State" or state string
            if loc:
                parts = [p.strip() for p in loc.split(",") if p.strip()]
                state_val = parts[-1] if parts else loc

        return UserResponse(
            id=user.id,
            full_name=user.full_name,
            email=user.email,
            phone_number=user.phone_number,
            role=user.role,
            account_status=user.account_status,
            created_at=user.created_at,
            state=state_val,
            district=district_val,
            village=village_val,
            preferred_language=lang_val,
            farm_size=farm_size_val,
            soil_type=soil_type_val,
            access_token=access_token,
            token_type="bearer",
            expires_in=expires_in,
        )

    @staticmethod
    async def register_user(
        db: AsyncSession,
        req: UserRegisterRequest,
        ip_address: Optional[str] = None,
    ) -> UserResponse:
        """
        Registers a new farmer user with strict role enforcement, duplicate email & mobile checks,
        bcrypt password hashing, FarmProfile creation, and immediate JWT token issuance.
        """
        # Enforce role restriction: public registrations cannot create admin or expert accounts
        requested_role = (req.role or "farmer").strip().lower()
        if requested_role != "farmer":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Public registration as admin or expert is not permitted. Only authorized administrators can grant elevated roles.",
            )

        # Validate duplicate email
        normalized_email = req.email.strip().lower()
        existing = await db.execute(
            select(User).where(func.lower(User.email) == normalized_email)
        )
        if existing.scalars().first():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="An account with this email address already exists.",
            )

        # Validate duplicate mobile number if supplied
        clean_phone = req.phone_number.strip() if (req.phone_number and req.phone_number.strip()) else None
        req_phone_digits = normalize_phone_digits(clean_phone)
        if req_phone_digits:
            phone_rows = (
                await db.execute(select(User.id, User.phone_number).where(User.phone_number.is_not(None)))
            ).all()
            for _, existing_phone in phone_rows:
                if normalize_phone_digits(existing_phone) == req_phone_digits:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="An account with this mobile number already exists.",
                    )

        # Secure bcrypt password hashing
        hashed_pwd = hash_password(req.password)

        # Create user record strictly as farmer
        user = User(
            full_name=req.full_name.strip(),
            email=normalized_email,
            phone_number=clean_phone,
            hashed_password=hashed_pwd,
            role="farmer",
            account_status="active",
        )
        db.add(user)
        await db.flush()

        # Persist Farmer Profile (state, district, village, preferred_language) cleanly
        state_str = (req.state or "Telangana").strip()
        district_str = req.district.strip() if (req.district and req.district.strip()) else None
        village_str = req.village.strip() if (req.village and req.village.strip()) else None
        lang_str = (req.preferred_language or "English").strip()

        loc_parts = [p for p in (village_str, district_str, state_str) if p]
        farm_profile = FarmProfile(
            user_id=user.id,
            farm_location=", ".join(loc_parts) if loc_parts else state_str,
            district=district_str,
            village=village_str,
            farm_size=Decimal("2.00"),
            soil_type="Loamy Soil",
            preferred_language=lang_str,
        )
        db.add(farm_profile)

        # Audit log registration
        audit = AuditLog(
            user_id=user.id,
            action="USER_REGISTER",
            resource_type="user",
            resource_id=str(user.id),
            details={"email": user.email, "role": user.role, "language": lang_str},
            ip_address=ip_address,
        )
        db.add(audit)
        await db.commit()
        await db.refresh(user)

        token = create_access_token(subject=user.id, role=user.role)
        expires_in = settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60

        logger.info(f"Registered new farmer: {user.email} (ID: {user.id})")
        return await AuthService.serialize_user_with_profile(
            db, user, access_token=token, expires_in=expires_in
        )

    @staticmethod
    async def authenticate_user(
        db: AsyncSession,
        req: UserLoginRequest,
        ip_address: Optional[str] = None,
    ) -> TokenResponse:
        """Validates credentials with rate limiting, verifies account activation, and returns signed JWT."""
        normalized_email = req.email.strip().lower()
        rate_key = f"{ip_address or 'local'}:{normalized_email}"
        _check_login_rate_limit(rate_key)

        result = await db.execute(
            select(User).where(func.lower(User.email) == normalized_email)
        )
        user = result.scalars().first()

        # Secure password verification
        if not user or not verify_password(req.password, user.hashed_password):
            _record_failed_login(rate_key)
            logger.warning(f"Failed login attempt for: {normalized_email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Account status check
        if user.account_status != "active":
            logger.warning(f"Login blocked for non-active account: {normalized_email} (status: {user.account_status})")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Account is {user.account_status}. Please contact support or an administrator.",
            )

        # Clear rate limit bucket on valid login
        _FAILED_LOGIN_ATTEMPTS.pop(rate_key, None)

        # Generate JWT token
        token = create_access_token(
            subject=user.id,
            role=user.role,
        )
        expires_in = settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60

        # Audit log login
        audit = AuditLog(
            user_id=user.id,
            action="USER_LOGIN",
            resource_type="auth",
            resource_id=str(user.id),
            details={"email": user.email, "role": user.role},
            ip_address=ip_address,
        )
        db.add(audit)
        await db.commit()

        user_payload = await AuthService.serialize_user_with_profile(
            db, user, access_token=None, expires_in=None
        )
        logger.info(f"User logged in successfully: {user.email} (Role: {user.role})")
        return TokenResponse(
            access_token=token,
            token_type="bearer",
            expires_in=expires_in,
            user=user_payload,
        )

    @staticmethod
    async def logout_user(
        db: AsyncSession,
        user: Optional[User],
        ip_address: Optional[str] = None,
    ) -> None:
        """Records logout audit event cleanly."""
        if user:
            audit = AuditLog(
                user_id=user.id,
                action="USER_LOGOUT",
                resource_type="auth",
                resource_id=str(user.id),
                details={"email": user.email, "role": user.role},
                ip_address=ip_address,
            )
            db.add(audit)
            await db.commit()
