"""
Authentication Schemas
=====================

Pydantic models for authentication and authorization.

Key concepts:
- JWT token structure
- Login credentials
- Token refresh patterns
"""

from pydantic import BaseModel


class Token(BaseModel):
    """JWT token response."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """
    Data extracted from JWT token.

    Used internally for authentication.
    """

    user_id: int
    username: str
    role: str


class LoginRequest(BaseModel):
    """Login credentials."""

    username: str
    password: str


class RefreshTokenRequest(BaseModel):
    """Refresh token request."""

    refresh_token: str
