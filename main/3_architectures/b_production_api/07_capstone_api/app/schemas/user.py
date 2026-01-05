"""
User Schemas
============

Pydantic models for user request/response validation.

Key concepts:
- Separation of Create/Update/Response schemas
- Field validation with Pydantic
- ConfigDict for ORM mode
- Password handling (never return hashed_password!)
"""

from datetime import datetime

from pydantic import BaseModel, EmailStr, Field, field_validator

from app.models.user import Role


class UserBase(BaseModel):
    """Base user schema with common fields."""

    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50, pattern="^[a-zA-Z0-9_-]+$")
    full_name: str | None = Field(None, max_length=100)


class UserCreate(UserBase):
    """
    Schema for creating a new user.

    Note: password is plaintext here, but will be hashed before storing.
    """

    password: str = Field(..., min_length=8, max_length=100)

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        """
        Validate password strength.

        Requirements:
        - At least 8 characters
        - Contains at least one uppercase letter
        - Contains at least one lowercase letter
        - Contains at least one digit
        """
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(c.islower() for c in v):
            raise ValueError("Password must contain at least one lowercase letter")
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one digit")
        return v


class UserUpdate(BaseModel):
    """Schema for updating user information."""

    email: EmailStr | None = None
    full_name: str | None = Field(None, max_length=100)
    password: str | None = Field(None, min_length=8, max_length=100)


class User(UserBase):
    """
    Schema for user responses.

    This is what the API returns. Note that we NEVER return the password!
    """

    id: int
    role: Role
    is_active: bool
    created_at: datetime
    last_login: datetime | None = None

    model_config = {"from_attributes": True}  # Enable ORM mode for SQLAlchemy models


class UserInDB(User):
    """
    User schema with hashed password.

    Used internally, never returned to clients.
    """

    hashed_password: str
