"""
Dependency Injection
===================

FastAPI dependencies for authentication and authorization.

Key concepts:
- Dependency injection pattern
- Authentication via JWT tokens
- Role-based access control (RBAC)
- Reusable dependencies
"""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import Role, User
from app.schemas.auth import TokenData
from app.utils.auth import decode_token

# OAuth2 scheme for token extraction
# tokenUrl is the endpoint that provides tokens
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> User:
    """
    Get current authenticated user from JWT token.

    This is a core dependency used across protected endpoints.

    Usage:
        @app.get("/protected")
        async def protected_route(
            current_user: User = Depends(get_current_user)
        ):
            return {"user": current_user.username}

    Raises:
        HTTPException: 401 if token is invalid or user not found
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # Decode JWT token
        payload = decode_token(token)
        user_id: int | None = payload.get("user_id")

        if user_id is None:
            raise credentials_exception

        token_data = TokenData(
            user_id=user_id,
            username=payload.get("username", ""),
            role=payload.get("role", "user"),
        )

    except JWTError:
        raise credentials_exception

    # Fetch user from database
    result = await db.execute(select(User).where(User.id == token_data.user_id))
    user = result.scalar_one_or_none()

    if user is None:
        raise credentials_exception

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user",
        )

    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    """
    Ensure user is active.

    This is redundant with get_current_user but shown for educational purposes.
    """
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


async def require_admin(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    """
    Require admin role.

    Usage:
        @app.delete("/users/{user_id}")
        async def delete_user(
            user_id: int,
            admin: User = Depends(require_admin)
        ):
            # Only admins can reach this code
            pass
    """
    if current_user.role != Role.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions. Admin role required.",
        )
    return current_user


async def require_manager(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    """
    Require manager or admin role.

    Usage:
        @app.post("/teams")
        async def create_team(
            team_data: TeamCreate,
            manager: User = Depends(require_manager)
        ):
            # Only managers/admins can create teams
            pass
    """
    if current_user.role not in (Role.ADMIN, Role.MANAGER):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions. Manager or Admin role required.",
        )
    return current_user
