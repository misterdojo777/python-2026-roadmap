"""
Production API - Module 05: Testing & Deployment
=================================================

Complete testing and CI/CD setup:
- pytest for FastAPI
- Test fixtures and factories
- Mocking external services
- GitHub Actions CI/CD
- Docker deployment
- Health checks and monitoring

Prerequisites: All previous Production API modules
Time: 2-3 hours
"""

print("TESTING FASTAPI APPLICATIONS")
# TESTING SETUP

print("""
Testing stack:
  - pytest: Test framework
  - pytest-asyncio: Async test support
  - httpx: Async HTTP client
  - faker: Generate test data
  - pytest-cov: Coverage reporting

Install:
  pip install pytest pytest-asyncio httpx faker pytest-cov
""")

test_setup = '''
# tests/conftest.py
import pytest
import pytest_asyncio
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.main import app
from app.database import Base, get_db

# Test database URL
TEST_DATABASE_URL = "sqlite+aiosqlite:///./test.db"

# Test engine
test_engine = create_async_engine(TEST_DATABASE_URL, echo=False)
TestSessionLocal = async_sessionmaker(test_engine, expire_on_commit=False)


@pytest_asyncio.fixture
async def db_session() -> AsyncSession:
    """Create test database session."""
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with TestSessionLocal() as session:
        yield session

    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def client(db_session: AsyncSession):
    """Create test client."""
    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()
'''

print(test_setup)

# TESTING ENDPOINTS

print("TESTING API ENDPOINTS")
endpoint_tests = '''
# tests/test_tasks.py
import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_task(client: AsyncClient):
    """Test creating a task."""
    response = await client.post(
        "/tasks",
        json={"title": "Test Task", "description": "Test", "priority": "high"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["priority"] == "high"
    assert "id" in data


@pytest.mark.asyncio
async def test_list_tasks(client: AsyncClient):
    """Test listing tasks."""
    # Create test tasks
    await client.post("/tasks", json={"title": "Task 1"})
    await client.post("/tasks", json={"title": "Task 2"})

    # List tasks
    response = await client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


@pytest.mark.asyncio
async def test_get_task(client: AsyncClient):
    """Test getting a specific task."""
    # Create task
    create_response = await client.post("/tasks", json={"title": "Test"})
    task_id = create_response.json()["id"]

    # Get task
    response = await client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["id"] == task_id


@pytest.mark.asyncio
async def test_update_task(client: AsyncClient):
    """Test updating a task."""
    # Create task
    create_response = await client.post("/tasks", json={"title": "Original"})
    task_id = create_response.json()["id"]

    # Update task
    response = await client.put(
        f"/tasks/{task_id}",
        json={"title": "Updated", "completed": True}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated"
    assert data["completed"] is True


@pytest.mark.asyncio
async def test_delete_task(client: AsyncClient):
    """Test deleting a task."""
    # Create task
    create_response = await client.post("/tasks", json={"title": "To Delete"})
    task_id = create_response.json()["id"]

    # Delete task
    response = await client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204

    # Verify deletion
    get_response = await client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404


@pytest.mark.asyncio
async def test_task_not_found(client: AsyncClient):
    """Test getting non-existent task."""
    response = await client.get("/tasks/9999")
    assert response.status_code == 404
'''

print(endpoint_tests)

# TESTING AUTH

print("TESTING AUTHENTICATION")
auth_tests = '''
# tests/test_auth.py
import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_login_success(client: AsyncClient):
    """Test successful login."""
    # Create user
    await client.post(
        "/register",
        json={"username": "testuser", "password": "testpass123", "email": "test@test.com"}
    )

    # Login
    response = await client.post(
        "/token",
        data={"username": "testuser", "password": "testpass123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


@pytest.mark.asyncio
async def test_login_invalid_credentials(client: AsyncClient):
    """Test login with invalid credentials."""
    response = await client.post(
        "/token",
        data={"username": "wrong", "password": "wrong"}
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_protected_endpoint_no_auth(client: AsyncClient):
    """Test accessing protected endpoint without authentication."""
    response = await client.get("/users/me")
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_protected_endpoint_with_auth(client: AsyncClient):
    """Test accessing protected endpoint with authentication."""
    # Register and login
    await client.post(
        "/register",
        json={"username": "testuser", "password": "testpass123", "email": "test@test.com"}
    )
    login_response = await client.post(
        "/token",
        data={"username": "testuser", "password": "testpass123"}
    )
    token = login_response.json()["access_token"]

    # Access protected endpoint
    response = await client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"
'''

print(auth_tests)

# CI/CD WITH GITHUB ACTIONS

print("CI/CD - GitHub Actions")
github_actions = '''
# .github/workflows/ci.yml
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest

    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_PASSWORD: postgres
          POSTGRES_DB: testdb
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'

    - name: Cache dependencies
      uses: actions/cache@v3
      with:
        path: ~/.cache/pip
        key: ${{ runner.os }}-pip-${{ hashFiles('**/requirements.txt') }}

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install pytest pytest-asyncio pytest-cov

    - name: Run linters
      run: |
        pip install ruff mypy
        ruff check .
        mypy app

    - name: Run tests
      env:
        DATABASE_URL: postgresql://postgres:postgres@localhost/testdb
      run: |
        pytest tests/ -v --cov=app --cov-report=xml

    - name: Upload coverage
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml

  build:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'

    steps:
    - uses: actions/checkout@v3

    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@v2

    - name: Login to DockerHub
      uses: docker/login-action@v2
      with:
        username: ${{ secrets.DOCKERHUB_USERNAME }}
        password: ${{ secrets.DOCKERHUB_TOKEN }}

    - name: Build and push
      uses: docker/build-push-action@v4
      with:
        context: .
        push: true
        tags: myapp/api:${{ github.sha }},myapp/api:latest
        cache-from: type=registry,ref=myapp/api:latest
        cache-to: type=inline

  deploy:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'

    steps:
    - name: Deploy to production
      run: |
        # Add deployment commands here
        # e.g., kubectl apply, docker-compose pull, etc.
        echo "Deploying to production..."
'''

print(github_actions)

print("""
CI/CD pipeline stages:
  1. Test: Run tests and linters
  2. Build: Build Docker image
  3. Deploy: Deploy to production

Best practices:
  - Run tests on every push
  - Cache dependencies
  - Parallel jobs when possible
  - Fail fast on errors
  - Deploy only from main branch
  - Use semantic versioning
  - Automated rollback on failure
""")

# DOCKER DEPLOYMENT

print("DOCKER DEPLOYMENT")
deployment_commands = '''
# Build and deploy
docker-compose -f docker-compose.prod.yml build
docker-compose -f docker-compose.prod.yml up -d

# Check logs
docker-compose logs -f api

# Run migrations
docker-compose exec api alembic upgrade head

# Scale services
docker-compose up -d --scale api=3

# Health check
curl http://localhost:8000/health

# Monitoring
docker stats
docker-compose ps
'''

print(deployment_commands)

# MONITORING

print("MONITORING AND HEALTH CHECKS")
monitoring_code = '''
# app/health.py
from fastapi import APIRouter
from sqlalchemy import text

router = APIRouter()


@router.get("/health")
async def health_check():
    """Basic health check."""
    return {
        "status": "healthy",
        "version": "1.0.0"
    }


@router.get("/health/detailed")
async def detailed_health_check(db: AsyncSession = Depends(get_db)):
    """Detailed health check with dependency checks."""
    checks = {}

    # Database check
    try:
        await db.execute(text("SELECT 1"))
        checks["database"] = "healthy"
    except Exception as e:
        checks["database"] = f"unhealthy: {str(e)}"

    # Redis check
    try:
        await redis.ping()
        checks["redis"] = "healthy"
    except Exception as e:
        checks["redis"] = f"unhealthy: {str(e)}"

    # Overall status
    overall = "healthy" if all(v == "healthy" for v in checks.values()) else "unhealthy"

    return {
        "status": overall,
        "checks": checks
    }
'''

print(monitoring_code)

# SUMMARY

print("MODULE SUMMARY")
print("""
✅ What you learned:
   1. pytest for FastAPI
   2. Test fixtures and factories
   3. Testing authenticated endpoints
   4. GitHub Actions CI/CD
   5. Docker deployment
   6. Health checks and monitoring
📚 Next: 06_background_jobs/ - Celery and Redis!

💡 Pro tips:
   - Test coverage > 80%
   - Test happy path and edge cases
   - Use fixtures for setup
   - Mock external services
   - CI/CD on every commit
   - Automated deployments
   - Monitor after deployment
   - Have rollback plan

🎯 Production checklist:
   - Comprehensive test suite
   - CI/CD pipeline
   - Automated deployments
   - Health checks
   - Logging and monitoring
   - Error tracking (Sentry)
   - Performance monitoring
   - Automated backups
""")


def main() -> None:
    """Main function."""
    print("\n🐍 Production API 05: Testing & Deployment")

if __name__ == "__main__":
    main()
