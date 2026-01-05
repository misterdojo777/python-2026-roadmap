"""
Authentication Router
====================

Endpoints for user registration, login, and token management.

Key concepts:
- OAuth2 password flow
- JWT token generation
- Password hashing
- User registration
"""

from datetime import datetime, timezone
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.auth import RefreshTokenRequest, Token
from app.schemas.user import User as UserSchema
from app.schemas.user import UserCreate
from app.utils.auth import (
    create_access_token,
    create_refresh_token,
    decode_token,
    get_password_hash,
    verify_password,
)

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> User:
    """
    Register a new user.

    Steps:
    1. Check if email/username already exists
    2. Hash the password (NEVER store plaintext!)
    3. Create user in database
    4. Return user data (without password!)

    Example:
        POST /auth/register
        {
            "email": "alice@example.com",
            "username": "alice",
            "password": "SecurePass123",
            "full_name": "Alice Smith"
        }
    """
    # Check if user already exists
    result = await db.execute(
        select(User).where(
            (User.email == user_data.email) | (User.username == user_data.username)
        )
    )
    existing_user = result.scalar_one_or_none()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email or username already registered",
        )

    # Hash password
    hashed_password = get_password_hash(user_data.password)

    # Create user
    new_user = User(
        email=user_data.email,
        username=user_data.username,
        full_name=user_data.full_name,
        hashed_password=hashed_password,
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    return new_user


@router.post("/login", response_model=Token)
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Token:
    """
    Login and get access token.

    OAuth2 password flow:
    1. User sends username + password
    2. Server validates credentials
    3. Server returns JWT access token
    4. Client includes token in subsequent requests

    Example:
        POST /auth/login
        Content-Type: application/x-www-form-urlencoded

        username=alice&password=SecurePass123

    Returns:
        {
            "access_token": "eyJ0eXAi...",
            "refresh_token": "eyJ0eXAi...",
            "token_type": "bearer"
        }

    Usage:
        Authorization: Bearer eyJ0eXAi...
    """
    # Find user
    result = await db.execute(select(User).where(User.username == form_data.username))
    user = result.scalar_one_or_none()

    # Verify credentials
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user",
        )

    # Update last login
    user.last_login = datetime.now(timezone.utc)
    await db.commit()

    # Create tokens
    token_data = {
        "user_id": user.id,
        "username": user.username,
        "role": user.role.value,
    }

    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token(token_data)

    return Token(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
    )


@router.post("/refresh", response_model=Token)
async def refresh_token(
    refresh_request: RefreshTokenRequest,
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Token:
    """
    Get new access token using refresh token.

    Refresh tokens have longer expiration (7 days vs 30 minutes).
    This allows users to stay logged in without re-entering password.

    Example:
        POST /auth/refresh
        {
            "refresh_token": "eyJ0eXAi..."
        }
    """
    try:
        # Decode refresh token
        payload = decode_token(refresh_request.refresh_token)
        user_id: int = payload.get("user_id")

        # Verify user still exists and is active
        result = await db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()

        if not user or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token",
            )

        # Create new tokens
        token_data = {
            "user_id": user.id,
            "username": user.username,
            "role": user.role.value,
        }

        access_token = create_access_token(token_data)
        new_refresh_token = create_refresh_token(token_data)

        return Token(
            access_token=access_token,
            refresh_token=new_refresh_token,
            token_type="bearer",
        )

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
        )


@router.get("/me", response_model=UserSchema)
async def get_current_user_info(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    """
    Get current user information.

    This demonstrates using the get_current_user dependency.

    Example:
        GET /auth/me
        Authorization: Bearer eyJ0eXAi...

        Response:
        {
            "id": 1,
            "email": "alice@example.com",
            "username": "alice",
            "role": "user",
            "is_active": true,
            "created_at": "2024-01-01T00:00:00Z"
        }
    """
    return current_user


@router.post("/logout")
async def logout(
    current_user: Annotated[User, Depends(get_current_user)],
) -> dict:
    """
    Logout user.

    Note: With JWT tokens, logout is typically handled client-side
    by deleting the token. For production, implement token blacklist
    or use Redis to track active tokens.

    Example:
        POST /auth/logout
        Authorization: Bearer eyJ0eXAi...
    """
    # In production: Add token to blacklist in Redis
    # await cache_set(f"blacklist:{token}", "1", ttl=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60)

    return {"message": "Successfully logged out"}
