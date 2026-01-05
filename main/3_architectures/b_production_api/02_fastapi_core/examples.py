"""
Production API - Module 02: FastAPI Core
=========================================

Master FastAPI for building production APIs:
- FastAPI basics and routing
- Pydantic models for validation
- Dependency injection
- Request/Response handling
- API documentation (Swagger/ReDoc)
- Error handling

Prerequisites: Docker setup module
Time: 3-4 hours
"""

from datetime import datetime
from enum import Enum
from typing import Annotated

from fastapi import FastAPI, HTTPException, Depends, Query, Path, status, APIRouter, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, EmailStr

### 1: FASTAPI BASICS

print("FASTAPI BASICS")
print("""
FastAPI is a modern, fast web framework for building APIs with Python.

Key features:
  ✓ Fast (high performance, on par with NodeJS and Go)
  ✓ Type hints throughout (Python 3.10+)
  ✓ Automatic API documentation (Swagger UI, ReDoc)
  ✓ Data validation with Pydantic
  ✓ Dependency injection system
  ✓ Async support (async/await)
  ✓ Standards-based (OpenAPI, JSON Schema)

Basic application:
""")

# Create FastAPI app
app = FastAPI(
    title="My API",
    description="A production-ready API",
    version="1.0.0",
)


@app.get("/")
def read_root() -> dict[str, str]:
    """Root endpoint."""
    return {"message": "Hello World"}


@app.get("/health")
def health_check() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy"}


print("""
Basic example created above:
  - FastAPI() creates the app
  - @app.get("/") defines a GET endpoint
  - Type hints for automatic validation
  - Returns dict automatically converted to JSON

To run:
  uvicorn main:app --reload

API docs available at:
  - http://localhost:8000/docs (Swagger UI)
  - http://localhost:8000/redoc (ReDoc)
""")


### 2: PYDANTIC MODELS

print("PYDANTIC MODELS - Data Validation")

class Priority(str, Enum):
    """Task priority enum."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TaskBase(BaseModel):
    """Base task model."""

    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: str | None = Field(None, max_length=1000)
    priority: Priority = Field(default=Priority.MEDIUM)
    completed: bool = Field(default=False)


class TaskCreate(TaskBase):
    """Model for creating a task."""

    pass


class TaskUpdate(BaseModel):
    """Model for updating a task (all fields optional)."""

    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = Field(None, max_length=1000)
    priority: Priority | None = None
    completed: bool | None = None


class Task(TaskBase):
    """Complete task model with ID and timestamps."""

    id: int
    created_at: datetime
    updated_at: datetime | None = None

    class Config:
        from_attributes = True  # For SQLAlchemy models


print("""
Pydantic models provide:
  - Automatic validation
  - Type conversion
  - Clear error messages
  - JSON serialization
  - OpenAPI schema generation

Example TaskBase model above demonstrates:
  - Field() for validation and metadata
  - Enums for choices
  - Optional fields with | None
  - Inheritance for DRY (Don't Repeat Yourself)
  - Config for ORM integration
""")


### 3: PATH AND QUERY PARAMETERS

print("PATH AND QUERY PARAMETERS")

@app.get("/items/{item_id}")
def read_item(
    item_id: Annotated[int, Path(gt=0, description="The ID of the item")],
    q: Annotated[str | None, Query(max_length=50)] = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> dict[str, int | str | None]:
    """Get item by ID with optional query parameters."""
    return {"item_id": item_id, "q": q, "skip": skip, "limit": limit}


print("""
Parameter types:

1. Path parameters (in URL path):
   @app.get("/items/{item_id}")
   - item_id: int

2. Query parameters (after ?):
   /items/1?q=search&skip=0&limit=10
   - q: Optional search query
   - skip: Pagination offset
   - limit: Max results

Validation with Annotated:
   - Path(gt=0): Greater than 0
   - Query(max_length=50): Max 50 chars
   - Query(ge=0): Greater than or equal to 0
   - Query(ge=1, le=100): Between 1 and 100
""")


### 4: REQUEST BODY

print("REQUEST BODY - POST/PUT/PATCH")
# In-memory storage for demo
tasks_db: list[Task] = []
next_id = 1


@app.post("/tasks", status_code=status.HTTP_201_CREATED, response_model=Task)
def create_task(task: TaskCreate) -> Task:
    """Create a new task."""
    global next_id

    new_task = Task(
        id=next_id,
        **task.model_dump(),
        created_at=datetime.now(),
    )

    tasks_db.append(new_task)
    next_id += 1

    return new_task


@app.get("/tasks", response_model=list[Task])
def list_tasks(
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    priority: Priority | None = None,
) -> list[Task]:
    """List tasks with optional filtering."""
    filtered = tasks_db

    if priority:
        filtered = [t for t in filtered if t.priority == priority]

    return filtered[skip : skip + limit]


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: Annotated[int, Path(gt=0)]) -> Task:
    """Get task by ID."""
    for task in tasks_db:
        if task.id == task_id:
            return task

    raise HTTPException(status_code=404, detail="Task not found")


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(
    task_id: Annotated[int, Path(gt=0)], task_update: TaskUpdate
) -> Task:
    """Update a task."""
    for idx, task in enumerate(tasks_db):
        if task.id == task_id:
            # Update only provided fields
            update_data = task_update.model_dump(exclude_unset=True)
            updated_task = task.model_copy(update=update_data)
            updated_task.updated_at = datetime.now()
            tasks_db[idx] = updated_task
            return updated_task

    raise HTTPException(status_code=404, detail="Task not found")


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: Annotated[int, Path(gt=0)]) -> None:
    """Delete a task."""
    for idx, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db.pop(idx)
            return

    raise HTTPException(status_code=404, detail="Task not found")


print("""
CRUD operations:
  - POST /tasks: Create new task
  - GET /tasks: List all tasks (with filtering)
  - GET /tasks/{id}: Get specific task
  - PUT /tasks/{id}: Update task
  - DELETE /tasks/{id}: Delete task

Key concepts:
  - request body parsed as Pydantic model
  - response_model for serialization
  - status_code for HTTP status
  - HTTPException for errors
  - model_dump() to convert Pydantic to dict
  - model_copy(update=...) for partial updates
""")


### 5: DEPENDENCY INJECTION

print("DEPENDENCY INJECTION")

# Dependency functions
def get_current_user() -> dict[str, str]:
    """Simulate getting current user (auth will be in advanced module)."""
    return {"username": "testuser", "email": "test@example.com"}


def get_db_connection() -> dict[str, str]:
    """Simulate database connection."""
    return {"connection": "active"}


class Pagination:
    """Pagination dependency."""

    def __init__(
        self, skip: Annotated[int, Query(ge=0)] = 0, limit: Annotated[int, Query(ge=1, le=100)] = 10
    ) -> None:
        """Initialize pagination."""
        self.skip = skip
        self.limit = limit


@app.get("/users/me")
def get_me(current_user: Annotated[dict[str, str], Depends(get_current_user)]) -> dict[str, str]:
    """Get current user (requires authentication)."""
    return current_user


@app.get("/tasks-paginated", response_model=list[Task])
def list_tasks_paginated(
    pagination: Annotated[Pagination, Depends()],
    current_user: Annotated[dict[str, str], Depends(get_current_user)],
) -> list[Task]:
    """List tasks with pagination and auth."""
    return tasks_db[pagination.skip : pagination.skip + pagination.limit]


print("""
Dependency Injection benefits:
  - Code reuse (DRY principle)
  - Separation of concerns
  - Easy testing (mock dependencies)
  - Automatic documentation

Types of dependencies:
  1. Function dependencies: Depends(get_current_user)
  2. Class dependencies: Depends(Pagination)
  3. Nested dependencies (dependencies can have dependencies)

Common use cases:
  - Authentication/authorization
  - Database connections
  - Pagination
  - Rate limiting
  - Request validation
""")


### 6: ERROR HANDLING

print("ERROR HANDLING")

class ErrorResponse(BaseModel):
    """Standard error response."""

    detail: str
    code: str | None = None


@app.get("/items-safe/{item_id}")
def read_item_safe(item_id: int) -> dict[str, int]:
    """Safe item retrieval with proper error handling."""
    if item_id < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Item ID must be positive"
        )

    # Simulate item not found
    if item_id > 1000:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item {item_id} not found",
        )

    return {"item_id": item_id}


# Custom exception
class InvalidOperationError(Exception):
    """Custom business logic exception."""

    def __init__(self, message: str) -> None:
        """Initialize exception."""
        self.message = message


@app.exception_handler(InvalidOperationError)
async def invalid_operation_handler(
    request: Request, exc: InvalidOperationError
) -> JSONResponse:
    """Handle custom business logic exceptions."""
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": exc.message, "code": "INVALID_OPERATION"},
    )


print("""
Error handling patterns:

1. HTTPException (built-in):
   - Quick and standard
   - Automatic JSON response
   - Status code + detail message

2. Custom exceptions:
   - Business logic errors
   - Custom exception handlers
   - Consistent error responses

3. Status codes:
   - 200 OK: Success
   - 201 Created: Resource created
   - 204 No Content: Success, no response body
   - 400 Bad Request: Invalid input
   - 401 Unauthorized: Not authenticated
   - 403 Forbidden: Not authorized
   - 404 Not Found: Resource doesn't exist
   - 422 Unprocessable Entity: Validation failed
   - 500 Internal Server Error: Server error
""")


### 7: RESPONSE MODELS

print("RESPONSE MODELS AND STATUS CODES")

class UserCreate(BaseModel):
    """User creation model."""

    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8)


class UserResponse(BaseModel):
    """User response (without password)."""

    id: int
    username: str
    email: EmailStr
    created_at: datetime


class UserWithToken(UserResponse):
    """User response with auth token."""

    access_token: str
    token_type: str = "bearer"


@app.post(
    "/users",
    response_model=UserWithToken,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
    description="Register a new user and return access token",
    response_description="User created successfully",
)
def create_user(user: UserCreate) -> UserWithToken:
    """Create new user (password excluded from response)."""
    # In production: hash password, save to DB, generate real token
    return UserWithToken(
        id=1,
        username=user.username,
        email=user.email,
        created_at=datetime.now(),
        access_token="fake-token-abc123",
    )


print("""
Response model benefits:
  - Exclude sensitive data (passwords)
  - Transform data (add computed fields)
  - Documentation (OpenAPI schema)
  - Validation (ensure correct response)

Multiple response models:
  - response_model: Success response
  - responses={404: {...}}: Error responses

Metadata for documentation:
  - summary: Short endpoint description
  - description: Detailed description
  - response_description: Response explanation
  - tags: Group endpoints
  - deprecated: Mark as deprecated
""")


### 8: ROUTERS

print("API ROUTERS - Organizing Endpoints")


# Create routers for different resource types
users_router = APIRouter(prefix="/users", tags=["users"])
tasks_router = APIRouter(prefix="/tasks", tags=["tasks"])


@users_router.get("/{user_id}")
def get_user(user_id: int) -> dict[str, int]:
    """Get user by ID."""
    return {"user_id": user_id}


@tasks_router.get("/{task_id}")
def get_task_router(task_id: int) -> dict[str, int]:
    """Get task by ID."""
    return {"task_id": task_id}


# Include routers in main app
# app.include_router(users_router)
# app.include_router(tasks_router)

print("""
Router organization:

# users.py
router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
def list_users(): ...

@router.get("/{user_id}")
def get_user(user_id: int): ...

# tasks.py
router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/")
def list_tasks(): ...

# main.py
from .users import router as users_router
from .tasks import router as tasks_router

app.include_router(users_router)
app.include_router(tasks_router)

Benefits:
  - Organize code by resource
  - Shared prefixes
  - Grouped documentation (tags)
  - Dependencies at router level
  - Easy to test modules independently
""")


# EXERCISES

print("EXERCISES - TRY IT YOURSELF!")
print("""
1. Create a Blog API with posts and comments
2. Add pagination to all list endpoints
3. Implement filtering and sorting
4. Create nested routers (/posts/{id}/comments)
5. Add comprehensive error handling

Challenge:
  Build a complete Task Management API:
  - User authentication (next module)
  - Tasks with categories and tags
  - File attachments
  - Search and filtering
  - Activity logging
  - Rate limiting
  - API versioning (/v1/tasks, /v2/tasks)
""")


# SUMMARY

print("MODULE SUMMARY")
print("""
✅ What you learned:
   1. FastAPI basics and routing
   2. Pydantic models for validation
   3. Path, query, and body parameters
   4. CRUD operations
   5. Dependency injection
   6. Error handling
   7. Response models
   8. API routers for organization
📚 Next: 03_database/ - SQLAlchemy 2.0 async!

💡 Pro tips:
   - Use Pydantic for all data validation
   - response_model excludes sensitive data
   - Dependency injection for reusable logic
   - Organize with routers
   - HTTPException for standard errors
   - Type hints throughout
   - Async for I/O operations (next module)
   - Document with summary/description

🎯 Production checklist:
   - Input validation on all endpoints
   - Proper error handling
   - API versioning
   - Rate limiting
   - Request/response logging
   - CORS configuration
   - Security headers
""")


def main() -> None:
    """Main function."""
    print("\n🐍 Production API 02: FastAPI Core")
    print("\nNote: This is a learning module. To run the API:")
    print("  1. Install: pip install fastapi uvicorn pydantic[email]")
    print("  2. Save code to a file (e.g., main.py)")
    print("  3. Run: uvicorn main:app --reload")
    print("  4. Visit: http://localhost:8000/docs")

if __name__ == "__main__":
    main()
