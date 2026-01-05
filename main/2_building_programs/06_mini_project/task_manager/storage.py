"""
Task Storage
============

JSON file-based task persistence.

Key concepts:
- File I/O with pathlib
- JSON serialization
- Error handling
- Atomic writes (write to temp, then rename)
"""

import json
from pathlib import Path

from task_manager.exceptions import StorageError, TaskNotFoundError
from task_manager.models import Priority, Status, Task


class TaskStorage:
    """
    Manages task persistence to JSON file.

    Uses JSON for human-readable storage.
    Could be extended to support databases.
    """

    def __init__(self, storage_path: Path | str = "tasks.json") -> None:
        """
        Initialize storage.

        Args:
            storage_path: Path to JSON file for task storage
        """
        self.storage_path = Path(storage_path)
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

        # Load existing tasks
        if self.storage_path.exists():
            self._load()

    def _load(self) -> None:
        """Load tasks from file."""
        try:
            with self.storage_path.open("r") as f:
                data = json.load(f)

            self._next_id = data.get("next_id", 1)

            self._tasks = {}
            for task_data in data.get("tasks", []):
                task = Task.from_dict(task_data)
                self._tasks[task.id] = task

        except (json.JSONDecodeError, IOError) as e:
            raise StorageError(f"Failed to load tasks: {e}", e) from e

    def _save(self) -> None:
        """Save tasks to file atomically."""
        try:
            # Convert tasks to serializable format
            data = {
                "next_id": self._next_id,
                "tasks": [task.to_dict() for task in self._tasks.values()],
            }

            # Write to temporary file first (atomic write)
            temp_path = self.storage_path.with_suffix(".tmp")
            with temp_path.open("w") as f:
                json.dump(data, f, indent=2)

            # Rename temp file to actual file (atomic on POSIX)
            temp_path.replace(self.storage_path)

        except IOError as e:
            raise StorageError(f"Failed to save tasks: {e}", e) from e

    def add_task(self, title: str, priority: Priority) -> Task:
        """
        Create and store new task.

        Args:
            title: Task description
            priority: Task priority

        Returns:
            Created task

        Raises:
            StorageError: If save fails
        """
        from datetime import datetime

        task = Task(
            id=self._next_id,
            title=title,
            priority=priority,
            status=Status.PENDING,
            created_at=datetime.now().isoformat(),
        )

        self._tasks[task.id] = task
        self._next_id += 1
        self._save()

        return task

    def get_task(self, task_id: int) -> Task:
        """
        Get task by ID.

        Args:
            task_id: Task ID to retrieve

        Returns:
            Task instance

        Raises:
            TaskNotFoundError: If task doesn't exist
        """
        task = self._tasks.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    def list_tasks(self, status: Status | None = None) -> list[Task]:
        """
        List all tasks, optionally filtered by status.

        Args:
            status: Optional status filter

        Returns:
            List of tasks
        """
        tasks = list(self._tasks.values())

        if status is not None:
            tasks = [t for t in tasks if t.status == status]

        # Sort by ID
        return sorted(tasks, key=lambda t: t.id)

    def update_task(self, task: Task) -> None:
        """
        Update existing task.

        Args:
            task: Task to update

        Raises:
            TaskNotFoundError: If task doesn't exist
            StorageError: If save fails
        """
        if task.id not in self._tasks:
            raise TaskNotFoundError(task.id)

        self._tasks[task.id] = task
        self._save()

    def delete_task(self, task_id: int) -> None:
        """
        Delete task by ID.

        Args:
            task_id: Task ID to delete

        Raises:
            TaskNotFoundError: If task doesn't exist
            StorageError: If save fails
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)

        del self._tasks[task_id]
        self._save()

    def complete_task(self, task_id: int) -> Task:
        """
        Mark task as completed.

        Args:
            task_id: Task ID to complete

        Returns:
            Updated task

        Raises:
            TaskNotFoundError: If task doesn't exist
            StorageError: If save fails
        """
        task = self.get_task(task_id)
        task.mark_completed()
        self._save()
        return task
