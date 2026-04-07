"""Auth endpoints - login & token refresh."""

from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, HTTPException, status
from jose import JWTError

from app.core.config import settings
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_refresh_token,
    verify_password,
)
from app.models.refresh_token import RefreshToken
from app.models.user import User
from app.schemas.auth import LoginRequest, RefreshRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="Authenticate and obtain token pair",
)
async def login(body: LoginRequest) -> TokenResponse:
    """Validate credentials and return an access + refresh token pair."""
    user = await User.find_one(User.email == body.email)
    if user is None or not verify_password(body.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive",
        )

    access_token = create_access_token(sub=user.email)
    refresh_jwt, jti = create_refresh_token(sub=user.email)

    await RefreshToken(
        jti=jti,
        user_id=str(user.id),
        expires_at=datetime.now(UTC) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
    ).insert()

    return TokenResponse(access_token=access_token, refresh_token=refresh_jwt)


@router.post(
    "/refresh",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="Rotate refresh token and obtain a new token pair",
)
async def refresh(body: RefreshRequest) -> TokenResponse:
    """Validate the refresh token, revoke it, and issue a fresh pair (rotation)."""
    try:
        payload = decode_refresh_token(body.refresh_token)
    except JWTError as err:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token",
        ) from err

    jti: str = payload["jti"]
    stored = await RefreshToken.find_one(RefreshToken.jti == jti)

    if stored is None or stored.revoked:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token has been revoked or does not exist",
        )

    # Revoke the old refresh token (rotation)
    stored.revoked = True
    await stored.save()

    sub: str = payload["sub"]
    new_access = create_access_token(sub=sub)
    new_refresh_jwt, new_jti = create_refresh_token(sub=sub)

    await RefreshToken(
        jti=new_jti,
        user_id=stored.user_id,
        expires_at=datetime.now(UTC) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS),
    ).insert()

    return TokenResponse(access_token=new_access, refresh_token=new_refresh_jwt)
