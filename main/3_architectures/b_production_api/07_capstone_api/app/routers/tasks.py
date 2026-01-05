"""
Tasks Router
============

CRUD endpoints for task management.

Key concepts:
- RESTful API design
- Query parameters for filtering
- Authorization (users can only modify their own tasks)
- Pagination
- Proper HTTP status codes
"""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.task import Task, TaskStatus
from app.models.user import User
from app.schemas.task import Task as TaskSchema
from app.schemas.task import TaskCreate, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=TaskSchema, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_data: TaskCreate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Task:
    """
    Create a new task.

    The current user becomes the owner.

    Example:
        POST /tasks
        Authorization: Bearer token...
        {
            "title": "Implement user authentication",
            "description": "Add JWT auth to API",
            "priority": "high",
            "due_date": "2024-12-31T23:59:59Z"
        }
    """
    new_task = Task(
        **task_data.model_dump(),
        owner_id=current_user.id,
    )

    db.add(new_task)
    await db.commit()
    await db.refresh(new_task)

    return new_task


@router.get("", response_model=list[TaskSchema])
async def list_tasks(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
    status_filter: TaskStatus | None = Query(None, description="Filter by status"),
    assigned_to_me: bool = Query(False, description="Show only tasks assigned to me"),
    skip: int = Query(0, ge=0, description="Number of tasks to skip"),
    limit: int = Query(100, ge=1, le=100, description="Maximum number of tasks"),
) -> list[Task]:
    """
    List tasks with filtering and pagination.

    Users see:
    - Tasks they own
    - Tasks assigned to them
    - Tasks in their teams

    Query parameters:
    - status_filter: Filter by task status
    - assigned_to_me: Only tasks assigned to current user
    - skip: Pagination offset
    - limit: Number of results (max 100)

    Example:
        GET /tasks?status_filter=todo&limit=20
    """
    # Build query
    query = select(Task).where(
        (Task.owner_id == current_user.id)
        | (Task.assigned_to_id == current_user.id)
    )

    # Apply filters
    if status_filter:
        query = query.where(Task.status == status_filter)

    if assigned_to_me:
        query = query.where(Task.assigned_to_id == current_user.id)

    # Apply pagination
    query = query.offset(skip).limit(limit)

    # Execute
    result = await db.execute(query)
    tasks = result.scalars().all()

    return list(tasks)


@router.get("/{task_id}", response_model=TaskSchema)
async def get_task(
    task_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Task:
    """
    Get a specific task by ID.

    Users can only view tasks they own or are assigned to.

    Example:
        GET /tasks/123
    """
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    # Authorization check
    if task.owner_id != current_user.id and task.assigned_to_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this task",
        )

    return task


@router.put("/{task_id}", response_model=TaskSchema)
async def update_task(
    task_id: int,
    task_update: TaskUpdate,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Task:
    """
    Update a task.

    Only the task owner can update it.
    Demonstrates partial updates (only provided fields are updated).

    Example:
        PUT /tasks/123
        {
            "status": "in_progress",
            "priority": "urgent"
        }
    """
    # Fetch task
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    # Authorization check
    if task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this task",
        )

    # Update fields (only non-None values)
    update_data = task_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)

    await db.commit()
    await db.refresh(task)

    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> None:
    """
    Delete a task.

    Only the task owner can delete it.

    Example:
        DELETE /tasks/123

    Returns:
        204 No Content on success
    """
    # Fetch task
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    # Authorization check
    if task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this task",
        )

    await db.delete(task)
    await db.commit()


@router.post("/{task_id}/assign", response_model=TaskSchema)
async def assign_task(
    task_id: int,
    assignee_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Task:
    """
    Assign task to a user.

    Only the task owner can assign it.

    Example:
        POST /tasks/123/assign?assignee_id=456
    """
    # Fetch task
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    # Authorization check
    if task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to assign this task",
        )

    # Verify assignee exists
    result = await db.execute(select(User).where(User.id == assignee_id))
    assignee = result.scalar_one_or_none()

    if not assignee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Assignee not found",
        )

    task.assigned_to_id = assignee_id
    await db.commit()
    await db.refresh(task)

    return task


@router.post("/{task_id}/complete", response_model=TaskSchema)
async def complete_task(
    task_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> Task:
    """
    Mark task as completed.

    Owner or assignee can complete the task.

    Example:
        POST /tasks/123/complete
    """
    from datetime import datetime, timezone

    # Fetch task
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    # Authorization check
    if task.owner_id != current_user.id and task.assigned_to_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to complete this task",
        )

    task.status = TaskStatus.DONE
    task.completed_at = datetime.now(timezone.utc)

    await db.commit()
    await db.refresh(task)

    return task
