"""
Team Schemas
============

Pydantic models for team request/response validation.
"""

from datetime import datetime

from pydantic import BaseModel, Field


class TeamBase(BaseModel):
    """Base team schema."""

    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)


class TeamCreate(TeamBase):
    """Schema for creating a team."""

    pass


class TeamUpdate(BaseModel):
    """Schema for updating a team."""

    name: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = None


class TeamMemberAdd(BaseModel):
    """Schema for adding a member to a team."""

    user_id: int
    role: str = "member"


class TeamMemberResponse(BaseModel):
    """Schema for team member information."""

    user_id: int
    username: str
    role: str
    joined_at: datetime

    model_config = {"from_attributes": True}


class Team(TeamBase):
    """Schema for team responses."""

    id: int
    owner_id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class TeamWithMembers(Team):
    """Team schema with member details."""

    members: list[TeamMemberResponse] = []
    task_count: int = 0
