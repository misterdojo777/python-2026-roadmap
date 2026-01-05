"""
Custom Exceptions
=================

Domain-specific exceptions for task management.

Key concepts:
- Exception hierarchy
- Specific error types for different failure modes
- Clear error messages
"""


class TaskError(Exception):
    """Base exception for all task-related errors."""


class TaskNotFoundError(TaskError):
    """Raised when a task with given ID doesn't exist."""

    def __init__(self, task_id: int) -> None:
        """Initialize with task ID."""
        super().__init__(f"Task with ID {task_id} not found")
        self.task_id = task_id


class InvalidTaskError(TaskError):
    """Raised when task data is invalid."""


class StorageError(TaskError):
    """Raised when file storage operations fail."""

    def __init__(self, message: str, original_error: Exception | None = None) -> None:
        """Initialize with message and optional original error."""
        super().__init__(message)
        self.original_error = original_error
