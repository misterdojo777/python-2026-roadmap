"""
Users Router
===========

Endpoints for user management.

Key concepts:
- Admin-only endpoints
- User profile management
- Role-based access control
"""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user, require_admin
from app.models.user import User
from app.schemas.user import User as UserSchema
from app.schemas.user import UserUpdate
from app.utils.auth import get_password_hash

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserSchema)
async def get_my_profile(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    """
    Get current user's profile.

    Example:
        GET /users/me
    """
    return current_user


@router.put("/me", response_model=UserSchema)
async def update_my_profile(
    user_update: UserUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> User:
    """
    Update current user's profile.

    Users can update their own information.

    Example:
        PUT /users/me
        {
            "full_name": "Alice Johnson",
            "email": "alice.johnson@example.com"
        }
    """
    # Update fields
    update_data = user_update.model_dump(exclude_unset=True)

    # Handle password separately
    if "password" in update_data:
        current_user.hashed_password = get_password_hash(update_data.pop("password"))

    # Update other fields
    for field, value in update_data.items():
        setattr(current_user, field, value)

    await db.commit()
    await db.refresh(current_user)

    return current_user


@router.get("", response_model=list[UserSchema])
async def list_users(
    admin: Annotated[User, Depends(require_admin)],
    db: Annotated[AsyncSession, Depends(get_db)],
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
) -> list[User]:
    """
    List all users (admin only).

    Example:
        GET /users?skip=0&limit=50
    """
    result = await db.execute(select(User).offset(skip).limit(limit))
    users = result.scalars().all()
    return list(users)


@router.get("/{user_id}", response_model=UserSchema)
async def get_user(
    user_id: int,
    admin: Annotated[User, Depends(require_admin)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> User:
    """
    Get user by ID (admin only).

    Example:
        GET /users/123
    """
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    admin: Annotated[User, Depends(require_admin)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> None:
    """
    Delete user (admin only).

    Note: Related tasks are handled by CASCADE in database.

    Example:
        DELETE /users/123
    """
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    # Prevent deleting yourself
    if user.id == admin.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete your own account",
        )

    await db.delete(user)
    await db.commit()
