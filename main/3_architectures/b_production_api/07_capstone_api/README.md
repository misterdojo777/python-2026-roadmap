# Production API Capstone: Task Management System

Complete production-ready API integrating all concepts from the Production API layer.

## 🎯 Features

- **Authentication**: JWT-based auth with refresh tokens
- **Authorization**: Role-based access control (RBAC)
- **Database**: PostgreSQL with SQLAlchemy 2.0 async
- **Background Jobs**: Celery for async tasks
- **Caching**: Redis for performance
- **Testing**: Comprehensive pytest suite
- **CI/CD**: GitHub Actions pipeline
- **Docker**: Multi-container deployment
- **Monitoring**: Health checks and metrics
- **Documentation**: Auto-generated OpenAPI docs

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│            Nginx (Reverse Proxy)             │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│         FastAPI Application (3 instances)    │
│  - REST API endpoints                        │
│  - JWT authentication                        │
│  - Pydantic validation                       │
└─────┬──────────────┬─────────────────┬──────┘
      │              │                 │
      ▼              ▼                 ▼
┌──────────┐  ┌──────────┐     ┌──────────┐
│PostgreSQL│  │  Redis   │     │  Celery  │
│ Database │  │  Cache   │     │ Workers  │
└──────────┘  └──────────┘     └──────────┘
```

## 📁 Project Structure

```
app/
├── main.py              # FastAPI app initialization
├── config.py            # Configuration management
├── database.py          # Database setup
├── celery_app.py        # Celery configuration
├── models/              # SQLAlchemy models
│   ├── user.py
│   ├── task.py
│   └── team.py
├── routers/             # API endpoints
│   ├── auth.py          # Authentication endpoints
│   ├── users.py         # User management
│   ├── tasks.py         # Task management
│   └── teams.py         # Team management
├── schemas/             # Pydantic models
│   ├── user.py
│   ├── task.py
│   └── team.py
├── services/            # Business logic
│   ├── auth_service.py
│   ├── task_service.py
│   └── team_service.py
├── tasks/               # Celery tasks
│   ├── email_tasks.py
│   ├── report_tasks.py
│   └── cleanup_tasks.py
├── middleware/          # Custom middleware
│   ├── timing.py
│   ├── logging.py
│   └── error_handling.py
└── utils/               # Utilities
    ├── auth.py
    ├── cache.py
    └── email.py

tests/
├── conftest.py          # Test fixtures
├── test_auth.py
├── test_tasks.py
└── test_teams.py

alembic/                 # Database migrations
├── versions/
└── env.py

.github/
└── workflows/
    └── ci.yml           # CI/CD pipeline

docker-compose.yml       # Development setup
docker-compose.prod.yml  # Production setup
Dockerfile              # Application image
requirements.txt        # Python dependencies
.env.example           # Environment template
```

## 🚀 Quick Start

### Development Setup

1. **Clone and setup**:
   ```bash
   git clone <repo>
   cd task-management-api
   cp .env.example .env
   ```

2. **Start services**:
   ```bash
   docker-compose up -d
   ```

3. **Run migrations**:
   ```bash
   docker-compose exec api alembic upgrade head
   ```

4. **Access API**:
   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs
   - Flower: http://localhost:5555

### Running Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=app --cov-report=html

# Specific test file
pytest tests/test_auth.py -v
```

## 📚 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get token
- `POST /auth/refresh` - Refresh access token
- `POST /auth/logout` - Logout

### Users
- `GET /users/me` - Get current user
- `PUT /users/me` - Update current user
- `GET /users/{id}` - Get user by ID (admin)
- `GET /users` - List users (admin)

### Tasks
- `POST /tasks` - Create task
- `GET /tasks` - List tasks (filtered)
- `GET /tasks/{id}` - Get task
- `PUT /tasks/{id}` - Update task
- `DELETE /tasks/{id}` - Delete task
- `POST /tasks/{id}/assign` - Assign to user
- `POST /tasks/{id}/complete` - Mark complete

### Teams
- `POST /teams` - Create team
- `GET /teams` - List teams
- `GET /teams/{id}` - Get team
- `PUT /teams/{id}` - Update team
- `POST /teams/{id}/members` - Add member
- `DELETE /teams/{id}/members/{user_id}` - Remove member

## 🔐 Authentication Flow

```
1. Register/Login → Receive JWT token
2. Include token in requests: Authorization: Bearer <token>
3. Token expires after 30 minutes
4. Use refresh token to get new access token
5. Logout invalidates refresh token
```

## 🎨 Key Patterns Demonstrated

### 1. Layered Architecture
```python
# Router → Service → Repository → Database
# Clean separation of concerns

# router
@router.post("/tasks")
async def create_task(
    task_data: TaskCreate,
    service: TaskService = Depends(get_task_service)
):
    return await service.create_task(task_data)

# service
class TaskService:
    async def create_task(self, task_data: TaskCreate):
        # Business logic here
        return await self.repository.create(task_data)

# repository
class TaskRepository:
    async def create(self, task_data: TaskCreate):
        # Database operations
        pass
```

### 2. Dependency Injection
```python
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
) -> User:
    # Validate token and get user
    pass

async def require_admin(
    current_user: User = Depends(get_current_user)
) -> User:
    if current_user.role != Role.ADMIN:
        raise HTTPException(403)
    return current_user
```

### 3. Background Tasks
```python
@celery_app.task
def send_welcome_email(user_id: int):
    # Send email asynchronously
    pass

# In endpoint
@router.post("/register")
async def register(user: UserCreate):
    new_user = await create_user(user)
    send_welcome_email.delay(new_user.id)  # Non-blocking
    return new_user
```

### 4. Caching Strategy
```python
@cache(expire=300)  # Cache for 5 minutes
async def get_user_tasks(user_id: int):
    return await db.query(Task).filter_by(owner_id=user_id).all()

# Invalidate on update
async def update_task(task_id: int, data: TaskUpdate):
    task = await update_task_in_db(task_id, data)
    await invalidate_cache(f"user_tasks:{task.owner_id}")
    return task
```

## 🧪 Testing Strategy

- **Unit Tests**: Services and utilities
- **Integration Tests**: API endpoints with test DB
- **E2E Tests**: Complete workflows
- **Load Tests**: Performance benchmarks

```python
# Example test
@pytest.mark.asyncio
async def test_create_task_authenticated(client, auth_headers):
    response = await client.post(
        "/tasks",
        json={"title": "Test Task"},
        headers=auth_headers
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Test Task"
```

## 📊 Monitoring

- **Health Checks**: `/health` and `/health/detailed`
- **Metrics**: Prometheus-compatible `/metrics`
- **Logging**: Structured JSON logs
- **Tracing**: Request ID tracking
- **Alerting**: Error rate thresholds

## 🚀 Deployment

### Production Deployment

```bash
# Build and push image
docker build -t myapp/api:latest .
docker push myapp/api:latest

# Deploy with docker-compose
docker-compose -f docker-compose.prod.yml up -d

# Or deploy to Kubernetes
kubectl apply -f k8s/
```

### Environment Variables

```bash
# Required
DATABASE_URL=postgresql://...
REDIS_URL=redis://...
SECRET_KEY=<strong-secret>

# Optional
ENV=production
DEBUG=False
LOG_LEVEL=INFO
```

## 📈 Performance Optimization

- **Connection Pooling**: 20 DB connections
- **Redis Caching**: Expensive queries cached
- **Async Operations**: Non-blocking I/O
- **Background Jobs**: Celery for heavy tasks
- **CDN**: Static assets
- **Compression**: gzip middleware

## 🔒 Security

- **JWT Tokens**: Secure authentication
- **Password Hashing**: bcrypt
- **CORS**: Configured origins
- **Rate Limiting**: Per-user limits
- **Input Validation**: Pydantic models
- **SQL Injection**: ORM protection
- **HTTPS**: TLS in production

## 🎉 Congratulations!

You've built a complete production-ready API with:
- ✅ Modern async Python
- ✅ Type safety throughout
- ✅ Comprehensive testing
- ✅ CI/CD pipeline
- ✅ Docker deployment
- ✅ Background jobs
- ✅ Monitoring and logging
- ✅ Security best practices

## 📚 Next Steps

1. Add more features (file uploads, webhooks)
2. Implement WebSocket support
3. Add GraphQL endpoint
4. Set up monitoring (Grafana, Prometheus)
5. Deploy to cloud (AWS, GCP, Azure)
6. Add API versioning (/v1, /v2)
7. Implement rate limiting per endpoint
8. Add comprehensive audit logging

## 🤝 Contributing

This is a learning project. Extend it with your own features!

## 📄 License

MIT License - Use for learning and production!
