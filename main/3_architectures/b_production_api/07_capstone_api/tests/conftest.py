"""
Test Configuration and Fixtures
===============================

Pytest fixtures for testing the FastAPI application.

Key concepts:
- Test database setup/teardown
- Test client with async support
- Authentication helpers
- Fixture scopes (function, module, session)
"""

import asyncio
from collections.abc import AsyncGenerator, Generator

import pytest
import pytest_asyncio
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import NullPool

from app.database import Base, get_db
from app.main import app
from app.models.user import Role, User
from app.utils.auth import create_access_token, get_password_hash

# Test database URL (use in-memory SQLite or separate test database)
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

# Create test engine
test_engine = create_async_engine(
    TEST_DATABASE_URL,
    poolclass=NullPool,  # Disable pooling for tests
)

# Create test session factory
TestSessionLocal = sessionmaker(
    test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)


@pytest.fixture(scope="session")
def event_loop() -> Generator:
    """
    Create event loop for async tests.

    Session-scoped to reuse across all tests.
    """
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="function")
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Create a fresh database for each test.

    Function-scoped ensures isolation between tests.

    Usage:
        async def test_something(db_session):
            user = User(username="test", ...)
            db_session.add(user)
            await db_session.commit()
    """
    # Create tables
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Create session
    async with TestSessionLocal() as session:
        yield session

    # Drop tables after test
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture(scope="function")
async def client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """
    Create test client with overridden database dependency.

    Usage:
        async def test_endpoint(client):
            response = await client.get("/health")
            assert response.status_code == 200
    """

    async def override_get_db() -> AsyncGenerator[AsyncSession, None]:
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def test_user(db_session: AsyncSession) -> User:
    """
    Create a test user.

    Usage:
        async def test_with_user(test_user, client):
            # test_user is already created in database
            assert test_user.username == "testuser"
    """
    user = User(
        email="test@example.com",
        username="testuser",
        full_name="Test User",
        hashed_password=get_password_hash("TestPass123"),
        role=Role.USER,
        is_active=True,
    )

    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)

    return user


@pytest_asyncio.fixture
async def test_admin(db_session: AsyncSession) -> User:
    """Create a test admin user."""
    admin = User(
        email="admin@example.com",
        username="admin",
        full_name="Admin User",
        hashed_password=get_password_hash("AdminPass123"),
        role=Role.ADMIN,
        is_active=True,
    )

    db_session.add(admin)
    await db_session.commit()
    await db_session.refresh(admin)

    return admin


@pytest.fixture
def auth_headers(test_user: User) -> dict[str, str]:
    """
    Get authentication headers for test user.

    Usage:
        async def test_protected_endpoint(client, auth_headers):
            response = await client.get("/users/me", headers=auth_headers)
            assert response.status_code == 200
    """
    token = create_access_token(
        data={
            "user_id": test_user.id,
            "username": test_user.username,
            "role": test_user.role.value,
        }
    )

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def admin_headers(test_admin: User) -> dict[str, str]:
    """Get authentication headers for admin user."""
    token = create_access_token(
        data={
            "user_id": test_admin.id,
            "username": test_admin.username,
            "role": test_admin.role.value,
        }
    )

    return {"Authorization": f"Bearer {token}"}
