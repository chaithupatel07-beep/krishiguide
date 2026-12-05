from typing import Optional
from fastapi import APIRouter, Depends, Request, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.database.connection import get_db
from app.schemas.auth import (
    UserRegisterRequest,
    UserLoginRequest,
    UserResponse,
    TokenResponse,
    ApiResponse,
)
from app.services.auth_service import AuthService
from app.api.deps import AUTH_COOKIE_NAME, get_current_user, get_optional_current_user
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["Authentication"])


def _set_auth_cookie(response: Response, token: str, max_age: int) -> None:
    is_prod = (settings.ENVIRONMENT or "").lower() == "production"
    response.set_cookie(
        key=AUTH_COOKIE_NAME,
        value=token,
        max_age=max_age,
        httponly=True,
        samesite="none" if is_prod else "lax",
        secure=is_prod,
        path="/",
    )


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new farmer account",
    description="Registers a new user account with default 'farmer' role. Self-registration as admin or expert is prohibited.",
)
async def register(
    req: UserRegisterRequest,
    request: Request,
    response: Response,
    db: AsyncSession = Depends(get_db),
):
    client_ip = request.client.host if request.client else None
    user_res = await AuthService.register_user(db, req, ip_address=client_ip)
    if user_res.access_token and user_res.expires_in:
        _set_auth_cookie(response, user_res.access_token, user_res.expires_in)
    return user_res


@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="User login with email and password",
    description="Authenticates credentials and returns a signed JWT access token plus sets an HttpOnly session cookie.",
)
async def login(
    req: UserLoginRequest,
    request: Request,
    response: Response,
    db: AsyncSession = Depends(get_db),
):
    client_ip = request.client.host if request.client else None
    token_response = await AuthService.authenticate_user(db, req, ip_address=client_ip)
    _set_auth_cookie(response, token_response.access_token, token_response.expires_in)
    return token_response


@router.get(
    "/me",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK,
    summary="Get current authenticated user profile",
    description="Returns the profile details of the currently authenticated active user.",
)
async def get_me(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await AuthService.serialize_user_with_profile(db, current_user)


@router.post(
    "/logout",
    response_model=ApiResponse,
    status_code=status.HTTP_200_OK,
    summary="Logout user and clear session cookie",
)
async def logout(
    request: Request,
    response: Response,
    current_user: Optional[User] = Depends(get_optional_current_user),
    db: AsyncSession = Depends(get_db),
):
    client_ip = request.client.host if request.client else None
    await AuthService.logout_user(db, current_user, ip_address=client_ip)
    response.delete_cookie(key=AUTH_COOKIE_NAME, path="/")
    return ApiResponse(success=True, message="Signed out successfully.")
