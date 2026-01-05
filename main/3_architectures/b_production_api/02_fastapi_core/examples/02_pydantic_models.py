"""
Pydantic Models - Example 2
===========================

Learn data validation with Pydantic.

Run:
    uvicorn examples.02_pydantic_models:app --reload
"""

from datetime import datetime
from enum import Enum

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, field_validator

app = FastAPI(title="Pydantic Validation Demo")


class Priority(str, Enum):
    """Task priority levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TaskCreate(BaseModel):
    """
    Schema for creating a task.

    Pydantic validates all fields automatically.
    """

    title: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=1000)
    priority: Priority = Priority.MEDIUM
    due_date: datetime | None = None

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty(cls, v: str) -> str:
        """Custom validation for title."""
        if not v.strip():
            raise ValueError("Title cannot be empty")
        return v.strip()


class Task(BaseModel):
    """Task response model (includes ID and timestamps)."""

    id: int
    title: str
    description: str | None
    priority: Priority
    completed: bool = False
    created_at: datetime
    due_date: datetime | None = None

    model_config = {"from_attributes": True}  # For ORM compatibility


class UserCreate(BaseModel):
    """User registration schema."""

    username: str = Field(..., min_length=3, max_length=50, pattern="^[a-zA-Z0-9_-]+$")
    email: EmailStr  # Built-in email validation
    password: str = Field(..., min_length=8)
    full_name: str | None = None


class User(BaseModel):
    """User response (never return password!)."""

    id: int
    username: str
    email: str
    full_name: str | None
    is_active: bool = True
    created_at: datetime


# Temporary storage
tasks: list[Task] = []
task_id_counter = 1


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: TaskCreate) -> Task:
    """
    Create a new task.

    Request body is automatically validated against TaskCreate schema.

    Args:
        task: Task data from request body

    Returns:
        Created task with ID and timestamp
    """
    global task_id_counter

    new_task = Task(
        id=task_id_counter,
        title=task.title,
        description=task.description,
        priority=task.priority,
        due_date=task.due_date,
        created_at=datetime.now(),
    )

    tasks.append(new_task)
    task_id_counter += 1

    return new_task


@app.get("/tasks", response_model=list[Task])
def list_tasks() -> list[Task]:
    """List all tasks."""
    return tasks


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    """Get specific task by ID."""
    for task in tasks:
        if task.id == task_id:
            return task

    from fastapi import HTTPException

    raise HTTPException(status_code=404, detail="Task not found")


# Try these requests:
"""
# Create task
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Learn FastAPI",
    "description": "Complete tutorial",
    "priority": "high"
  }'

# List tasks
curl http://localhost:8000/tasks

# Invalid task (will fail validation)
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "", "priority": "invalid"}'
"""


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
