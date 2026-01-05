"""
Task Schemas
============

Pydantic models for task request/response validation.

Key concepts:
- Enum validation
- Optional fields with defaults
- DateTime handling
- Nested relationships
"""

from datetime import datetime

from pydantic import BaseModel, Field

from app.models.task import TaskPriority, TaskStatus


class TaskBase(BaseModel):
    """Base task schema."""

    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = Field(None, max_length=2000)
    priority: TaskPriority = TaskPriority.MEDIUM
    due_date: datetime | None = None


class TaskCreate(TaskBase):
    """Schema for creating a task."""

    team_id: int | None = None


class TaskUpdate(BaseModel):
    """
    Schema for updating a task.

    All fields are optional to allow partial updates.
    """

    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = None
    status: TaskStatus | None = None
    priority: TaskPriority | None = None
    due_date: datetime | None = None
    assigned_to_id: int | None = None
    team_id: int | None = None


class Task(TaskBase):
    """Schema for task responses."""

    id: int
    status: TaskStatus
    owner_id: int
    assigned_to_id: int | None = None
    team_id: int | None = None
    created_at: datetime
    updated_at: datetime
    completed_at: datetime | None = None

    model_config = {"from_attributes": True}


class TaskWithDetails(Task):
    """Task schema with related user/team details."""

    owner_username: str | None = None
    assigned_to_username: str | None = None
    team_name: str | None = None

    @classmethod
    def from_task_model(cls, task: "Task") -> "TaskWithDetails":  # noqa: F821
        """Create from SQLAlchemy model with relationships loaded."""
        return cls(
            **task.__dict__,
            owner_username=task.owner.username if task.owner else None,
            assigned_to_username=task.assigned_to.username if task.assigned_to else None,
            team_name=task.team.name if task.team else None,
        )
