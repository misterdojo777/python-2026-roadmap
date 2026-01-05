# Getting Started - Task Management API

Complete guide to running the production FastAPI capstone project.

## Prerequisites

- Python 3.11+
- Docker and Docker Compose
- Git

## Quick Start (5 minutes)

### 1. Clone and Setup

```bash
# Navigate to capstone directory
cd 3_architectures/b_production_api/07_capstone_api

# Copy environment template
cp .env.example .env

# Edit .env and set SECRET_KEY (important!)
# Generate with: openssl rand -hex 32
```

### 2. Start with Docker Compose

```bash
# Start all services (PostgreSQL, Redis, API)
docker-compose up -d

# View logs
docker-compose logs -f api

# Check health
curl http://localhost:8000/health
```

### 3. Access the API

- **API**: http://localhost:8000
- **Interactive Docs (Swagger)**: http://localhost:8000/docs
- **Alternative Docs (ReDoc)**: http://localhost:8000/redoc
- **Database Admin (Adminer)**: http://localhost:8080

### 4. Create Your First User

```bash
# Register
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "demo@example.com",
    "username": "demo",
    "password": "DemoPass123",
    "full_name": "Demo User"
  }'

# Login (get token)
curl -X POST http://localhost:8000/auth/login \
  -F "username=demo" \
  -F "password=DemoPass123"

# Save the access_token from response!
```

### 5. Use the API

```bash
# Set your token
export TOKEN="your_access_token_here"

# Create a task
curl -X POST http://localhost:8000/tasks \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Learn FastAPI",
    "description": "Complete the capstone project",
    "priority": "high"
  }'

# List tasks
curl http://localhost:8000/tasks \
  -H "Authorization: Bearer $TOKEN"
```

## Development Setup (Local)

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

### 2. Setup Database

```bash
# Start PostgreSQL and Redis
docker-compose up -d db redis

# Run migrations
alembic upgrade head

# Or initialize database (dev only)
python -c "from app.database import init_db; import asyncio; asyncio.run(init_db())"
```

### 3. Run Application

```bash
# Development mode with hot reload
uvicorn app.main:app --reload

# Or using python
python -m app.main
```

## Running Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=app --cov-report=html

# Specific test file
pytest tests/test_auth.py -v

# Watch mode (requires pytest-watch)
ptw
```

## Database Migrations

```bash
# Create new migration
alembic revision --autogenerate -m "Add new column"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1

# View migration history
alembic history

# Current revision
alembic current
```

## Project Structure Explained

```
app/
├── main.py              # ⭐ Start here - FastAPI app init
├── config.py            # Settings management
├── database.py          # Database connection
├── dependencies.py      # DI for auth/authorization
├── models/              # 📊 Database models (SQLAlchemy)
│   ├── user.py          # User model with RBAC
│   ├── task.py          # Task model
│   └── team.py          # Team & membership models
├── schemas/             # ✅ Request/Response validation (Pydantic)
│   ├── user.py
│   ├── task.py
│   ├── team.py
│   └── auth.py
├── routers/             # 🛣️ API endpoints
│   ├── auth.py          # Register, login, tokens
│   ├── tasks.py         # Task CRUD
│   ├── users.py         # User management
│   └── teams.py         # Team management
├── middleware/          # 🔧 Cross-cutting concerns
│   ├── logging.py       # Request logging
│   ├── timing.py        # Performance monitoring
│   └── error_handler.py # Global error handling
└── utils/               # 🛠️ Helper functions
    ├── auth.py          # JWT & password hashing
    └── cache.py         # Redis caching

tests/
├── conftest.py          # Test fixtures & setup
├── test_auth.py         # Auth endpoint tests
└── test_tasks.py        # Task endpoint tests
```

## API Endpoints Overview

### Authentication (`/auth`)
- `POST /auth/register` - Create new user
- `POST /auth/login` - Get JWT token
- `POST /auth/refresh` - Refresh token
- `GET /auth/me` - Current user info
- `POST /auth/logout` - Logout

### Tasks (`/tasks`)
- `POST /tasks` - Create task
- `GET /tasks` - List tasks (with filters)
- `GET /tasks/{id}` - Get task
- `PUT /tasks/{id}` - Update task
- `DELETE /tasks/{id}` - Delete task
- `POST /tasks/{id}/assign` - Assign to user
- `POST /tasks/{id}/complete` - Mark complete

### Users (`/users`)
- `GET /users/me` - My profile
- `PUT /users/me` - Update profile
- `GET /users` - List all (admin)
- `GET /users/{id}` - Get user (admin)
- `DELETE /users/{id}` - Delete user (admin)

### Teams (`/teams`)
- `POST /teams` - Create team
- `GET /teams` - My teams
- `GET /teams/{id}` - Get team
- `PUT /teams/{id}` - Update team
- `DELETE /teams/{id}` - Delete team
- `POST /teams/{id}/members` - Add member
- `DELETE /teams/{id}/members/{user_id}` - Remove member

## Learning Path

### 1. Start with main.py
Understand how the FastAPI app is initialized, middleware is added, and routers are registered.

### 2. Explore routers/auth.py
See authentication flow:
- User registration
- Password hashing
- JWT token creation
- Login flow

### 3. Study models/user.py
Learn SQLAlchemy 2.0 async patterns:
- Model definition
- Relationships
- Enums for roles
- Timestamps

### 4. Review dependencies.py
Understand dependency injection:
- Token extraction
- User authentication
- Role-based access control

### 5. Check routers/tasks.py
See CRUD operations:
- Creating resources
- Filtering and pagination
- Authorization checks
- Partial updates

### 6. Examine tests/
Learn testing patterns:
- Async tests with pytest
- Test fixtures
- Authentication in tests
- Database isolation

## Common Tasks

### Add a New Endpoint

1. Create router function in `routers/`
2. Add Pydantic schema in `schemas/`
3. Add database model in `models/` (if needed)
4. Write tests in `tests/`

Example:
```python
# In routers/tasks.py
@router.get("/tasks/stats")
async def get_task_stats(
    current_user: Annotated[User, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> dict:
    """Get task statistics."""
    # Implementation
    pass
```

### Add Database Field

1. Update model in `models/`
2. Create migration: `alembic revision --autogenerate -m "Add field"`
3. Review migration in `alembic/versions/`
4. Apply: `alembic upgrade head`

### Add Authentication to Endpoint

```python
from app.dependencies import get_current_user, require_admin

@router.get("/protected")
async def protected_route(
    current_user: Annotated[User, Depends(get_current_user)]
):
    # Only authenticated users can access
    pass

@router.delete("/admin-only")
async def admin_route(
    admin: Annotated[User, Depends(require_admin)]
):
    # Only admins can access
    pass
```

## Production Deployment

### Environment Variables

Set these in production:

```bash
ENV=production
DEBUG=False
SECRET_KEY=<strong-random-key>
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/db
REDIS_URL=redis://host:6379/0
```

### Docker Production Build

```bash
# Build image
docker build -t task-api:v1.0.0 .

# Run container
docker run -d \
  -p 8000:8000 \
  --env-file .env.production \
  task-api:v1.0.0
```

### Health Checks

- Basic: `GET /health`
- Detailed: `GET /health/detailed` (checks DB, Redis)

Use these for:
- Docker healthcheck
- Kubernetes liveness/readiness probes
- Load balancer health checks

## Troubleshooting

### Can't connect to database
```bash
# Check if PostgreSQL is running
docker-compose ps db

# View database logs
docker-compose logs db

# Test connection
docker-compose exec db psql -U taskuser -d taskdb -c "SELECT 1;"
```

### Tests failing
```bash
# Ensure test dependencies installed
pip install -r requirements.txt

# Check test database connection
# Tests use SQLite by default (see conftest.py)

# Run with verbose output
pytest -vv
```

### Import errors
```bash
# Ensure you're in virtual environment
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Check PYTHONPATH
export PYTHONPATH=/path/to/07_capstone_api:$PYTHONPATH
```

## Next Steps

1. **Extend the API**: Add file uploads, webhooks, notifications
2. **Add GraphQL**: Implement GraphQL alongside REST
3. **WebSockets**: Real-time task updates
4. **Background Jobs**: Celery for async tasks
5. **Monitoring**: Prometheus metrics, Grafana dashboards
6. **Deploy**: AWS/GCP/Azure, Kubernetes

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy 2.0 Docs](https://docs.sqlalchemy.org/en/20/)
- [Pydantic V2 Docs](https://docs.pydantic.dev/latest/)
- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html)
- [JWT.io](https://jwt.io/) - Debug JWT tokens

## License

MIT - Use for learning and production!
