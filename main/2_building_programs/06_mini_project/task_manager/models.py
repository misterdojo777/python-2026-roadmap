"""
Data Models
===========

Task domain models using dataclasses and enums.

Key concepts:
- dataclass for structured data
- Enum for constrained choices
- Type hints throughout
- Validation in __post_init__
"""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from task_manager.exceptions import InvalidTaskError


class Priority(Enum):
    """Task priority levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

    def __str__(self) -> str:
        """Return string value."""
        return self.value


class Status(Enum):
    """Task completion status."""

    PENDING = "pending"
    COMPLETED = "completed"

    def __str__(self) -> str:
        """Return string value."""
        return self.value


@dataclass
class Task:
    """
    Task data model.

    Attributes:
        id: Unique task identifier
        title: Task description
        priority: Task priority level
        status: Completion status
        created_at: ISO format creation timestamp
        completed_at: ISO format completion timestamp (None if pending)
    """

    id: int
    title: str
    priority: Priority
    status: Status
    created_at: str
    completed_at: str | None = None

    def __post_init__(self) -> None:
        """Validate task data after initialization."""
        # Validate title
        if not self.title or not self.title.strip():
            raise InvalidTaskError("Task title cannot be empty")

        # Convert string enums to Enum instances if needed
        if isinstance(self.priority, str):
            self.priority = Priority(self.priority)

        if isinstance(self.status, str):
            self.status = Status(self.status)

    def to_dict(self) -> dict:
        """
        Convert task to dictionary for JSON serialization.

        Returns:
            Dictionary representation of task
        """
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority.value,
            "status": self.status.value,
            "created_at": self.created_at,
            "completed_at": self.completed_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """
        Create task from dictionary.

        Args:
            data: Dictionary with task data

        Returns:
            Task instance

        Raises:
            InvalidTaskError: If data is invalid
        """
        try:
            return cls(
                id=data["id"],
                title=data["title"],
                priority=Priority(data["priority"]),
                status=Status(data["status"]),
                created_at=data["created_at"],
                completed_at=data.get("completed_at"),
            )
        except (KeyError, ValueError) as e:
            raise InvalidTaskError(f"Invalid task data: {e}") from e

    def mark_completed(self) -> None:
        """Mark task as completed with current timestamp."""
        self.status = Status.COMPLETED
        self.completed_at = datetime.now().isoformat()

    def is_completed(self) -> bool:
        """Check if task is completed."""
        return self.status == Status.COMPLETED

    def __str__(self) -> str:
        """Human-readable string representation."""
        status_icon = "✓" if self.is_completed() else " "
        return f"[{status_icon}] #{self.id} {self.title} ({self.priority.value})"
