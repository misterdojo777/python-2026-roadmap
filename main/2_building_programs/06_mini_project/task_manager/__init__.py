"""
Task Manager - Production CLI Application
=========================================

A complete task management CLI demonstrating:
- Proper package structure
- Separation of concerns
- Type safety
- Error handling
- Testing patterns

Usage:
    from task_manager import TaskManager, Task, Priority

    manager = TaskManager()
    task = manager.add_task("Write docs", Priority.HIGH)
"""

from task_manager.exceptions import (
    InvalidTaskError,
    StorageError,
    TaskError,
    TaskNotFoundError,
)
from task_manager.models import Priority, Status, Task
from task_manager.storage import TaskStorage

__version__ = "1.0.0"

__all__ = [
    "Task",
    "Priority",
    "Status",
    "TaskStorage",
    "TaskError",
    "TaskNotFoundError",
    "InvalidTaskError",
    "StorageError",
]
