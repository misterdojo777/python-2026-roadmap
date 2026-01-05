"""
Task Tests
==========

Test task CRUD operations and permissions.
"""

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task, TaskPriority, TaskStatus
from app.models.user import User


@pytest.mark.asyncio
async def test_create_task(
    client: AsyncClient,
    test_user: User,
    auth_headers: dict,
):
    """Test creating a task."""
    response = await client.post(
        "/tasks",
        headers=auth_headers,
        json={
            "title": "Test Task",
            "description": "Test Description",
            "priority": "high",
        },
    )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["priority"] == "high"
    assert data["status"] == "todo"
    assert data["owner_id"] == test_user.id


@pytest.mark.asyncio
async def test_list_tasks(
    client: AsyncClient,
    test_user: User,
    auth_headers: dict,
    db_session: AsyncSession,
):
    """Test listing tasks."""
    # Create some tasks
    task1 = Task(
        title="Task 1",
        owner_id=test_user.id,
        status=TaskStatus.TODO,
        priority=TaskPriority.HIGH,
    )
    task2 = Task(
        title="Task 2",
        owner_id=test_user.id,
        status=TaskStatus.DONE,
        priority=TaskPriority.LOW,
    )

    db_session.add_all([task1, task2])
    await db_session.commit()

    # List all tasks
    response = await client.get("/tasks", headers=auth_headers)

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


@pytest.mark.asyncio
async def test_list_tasks_with_filter(
    client: AsyncClient,
    test_user: User,
    auth_headers: dict,
    db_session: AsyncSession,
):
    """Test listing tasks with status filter."""
    # Create tasks
    task1 = Task(
        title="Todo Task",
        owner_id=test_user.id,
        status=TaskStatus.TODO,
        priority=TaskPriority.MEDIUM,
    )
    task2 = Task(
        title="Done Task",
        owner_id=test_user.id,
        status=TaskStatus.DONE,
        priority=TaskPriority.MEDIUM,
    )

    db_session.add_all([task1, task2])
    await db_session.commit()

    # Filter by status
    response = await client.get(
        "/tasks?status_filter=todo",
        headers=auth_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["status"] == "todo"


@pytest.mark.asyncio
async def test_get_task(
    client: AsyncClient,
    test_user: User,
    auth_headers: dict,
    db_session: AsyncSession,
):
    """Test getting a specific task."""
    task = Task(
        title="Get This Task",
        owner_id=test_user.id,
        status=TaskStatus.TODO,
        priority=TaskPriority.MEDIUM,
    )

    db_session.add(task)
    await db_session.commit()
    await db_session.refresh(task)

    response = await client.get(f"/tasks/{task.id}", headers=auth_headers)

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task.id
    assert data["title"] == "Get This Task"


@pytest.mark.asyncio
async def test_update_task(
    client: AsyncClient,
    test_user: User,
    auth_headers: dict,
    db_session: AsyncSession,
):
    """Test updating a task."""
    task = Task(
        title="Original Title",
        owner_id=test_user.id,
        status=TaskStatus.TODO,
        priority=TaskPriority.LOW,
    )

    db_session.add(task)
    await db_session.commit()
    await db_session.refresh(task)

    # Update task
    response = await client.put(
        f"/tasks/{task.id}",
        headers=auth_headers,
        json={
            "title": "Updated Title",
            "status": "in_progress",
            "priority": "high",
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["status"] == "in_progress"
    assert data["priority"] == "high"


@pytest.mark.asyncio
async def test_delete_task(
    client: AsyncClient,
    test_user: User,
    auth_headers: dict,
    db_session: AsyncSession,
):
    """Test deleting a task."""
    task = Task(
        title="Delete Me",
        owner_id=test_user.id,
        status=TaskStatus.TODO,
        priority=TaskPriority.MEDIUM,
    )

    db_session.add(task)
    await db_session.commit()
    await db_session.refresh(task)

    # Delete task
    response = await client.delete(f"/tasks/{task.id}", headers=auth_headers)

    assert response.status_code == 204

    # Verify deletion
    get_response = await client.get(f"/tasks/{task.id}", headers=auth_headers)
    assert get_response.status_code == 404


@pytest.mark.asyncio
async def test_complete_task(
    client: AsyncClient,
    test_user: User,
    auth_headers: dict,
    db_session: AsyncSession,
):
    """Test marking task as complete."""
    task = Task(
        title="Complete Me",
        owner_id=test_user.id,
        status=TaskStatus.IN_PROGRESS,
        priority=TaskPriority.MEDIUM,
    )

    db_session.add(task)
    await db_session.commit()
    await db_session.refresh(task)

    # Complete task
    response = await client.post(
        f"/tasks/{task.id}/complete",
        headers=auth_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "done"
    assert data["completed_at"] is not None


@pytest.mark.asyncio
async def test_cannot_update_others_task(
    client: AsyncClient,
    test_user: User,
    test_admin: User,
    auth_headers: dict,
    db_session: AsyncSession,
):
    """Test that users cannot update tasks they don't own."""
    # Create task owned by admin
    task = Task(
        title="Admin's Task",
        owner_id=test_admin.id,
        status=TaskStatus.TODO,
        priority=TaskPriority.MEDIUM,
    )

    db_session.add(task)
    await db_session.commit()
    await db_session.refresh(task)

    # Try to update with test_user's token
    response = await client.put(
        f"/tasks/{task.id}",
        headers=auth_headers,
        json={"title": "Hacked!"},
    )

    assert response.status_code == 403  # Forbidden
