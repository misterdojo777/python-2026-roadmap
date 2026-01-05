"""
FastAPI Main Application
========================

This is the entry point for the production API application.

Key concepts demonstrated:
- FastAPI app initialization with metadata
- CORS middleware configuration
- Custom middleware integration
- Router registration
- Lifespan events (startup/shutdown)
- Health check endpoints
- API documentation configuration

To run:
    uvicorn app.main:app --reload

API documentation:
    - Swagger UI: http://localhost:8000/docs
    - ReDoc: http://localhost:8000/redoc
    - OpenAPI JSON: http://localhost:8000/openapi.json
"""

import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.database import close_db, init_db
from app.middleware import LoggingMiddleware, TimingMiddleware, add_error_handlers
from app.routers import auth, tasks, teams, users
from app.utils.cache import close_cache

# Configure logging
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    """
    Lifespan events for startup and shutdown.

    This replaces the deprecated @app.on_event decorators.

    Startup:
    - Initialize database (in production, use migrations)
    - Connect to Redis
    - Any other startup tasks

    Shutdown:
    - Close database connections
    - Close Redis connection
    - Cleanup resources
    """
    # Startup
    logger.info("Starting up application...")
    logger.info(f"Environment: {settings.ENV}")
    logger.info(f"Debug mode: {settings.DEBUG}")

    # Initialize database (in dev only, use Alembic in production)
    if settings.is_development:
        logger.info("Initializing database tables...")
        await init_db()

    logger.info("Application startup complete")

    yield

    # Shutdown
    logger.info("Shutting down application...")
    await close_db()
    await close_cache()
    logger.info("Application shutdown complete")


# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="""
    **Production-Ready Task Management API**

    A comprehensive REST API built with FastAPI, demonstrating best practices for:
    - Authentication & Authorization (JWT + RBAC)
    - Database operations (SQLAlchemy 2.0 async)
    - Caching (Redis)
    - Testing and CI/CD
    - Docker deployment

    ## Features

    - ✅ **JWT Authentication** - Secure token-based auth
    - ✅ **Role-Based Access Control** - Admin, Manager, User roles
    - ✅ **Task Management** - Full CRUD with assignments
    - ✅ **Team Collaboration** - Team creation and member management
    - ✅ **Filtering & Pagination** - Efficient data retrieval
    - ✅ **Async Operations** - High performance with async/await
    - ✅ **Type Safety** - 100% type hints
    - ✅ **Auto Documentation** - OpenAPI/Swagger

    ## Quick Start

    1. Register: `POST /auth/register`
    2. Login: `POST /auth/login`
    3. Use token: `Authorization: Bearer <token>`

    ## Architecture

    ```
    Router → Dependency → Service → Repository → Database
    ```

    All endpoints are protected by authentication unless in /auth.
    """,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# Add CORS middleware
# In production, restrict to specific origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add custom middleware
app.add_middleware(TimingMiddleware)
app.add_middleware(LoggingMiddleware)

# Add error handlers
add_error_handlers(app)

# Register routers
app.include_router(auth.router)
app.include_router(tasks.router)
app.include_router(users.router)
app.include_router(teams.router)


# Root endpoint
@app.get("/", tags=["Root"])
async def root() -> dict:
    """
    Root endpoint - API information.

    Returns basic API info and links to documentation.
    """
    return {
        "message": "Task Management API",
        "version": settings.VERSION,
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health",
    }


# Health check endpoints
@app.get("/health", tags=["Health"])
async def health_check() -> JSONResponse:
    """
    Basic health check.

    Returns 200 OK if the API is running.

    Used by:
    - Docker healthcheck
    - Kubernetes liveness probe
    - Load balancers
    """
    return JSONResponse(
        status_code=200,
        content={
            "status": "healthy",
            "environment": settings.ENV,
        },
    )


@app.get("/health/detailed", tags=["Health"])
async def detailed_health_check() -> dict:
    """
    Detailed health check with dependency status.

    Checks:
    - Database connectivity
    - Redis connectivity
    - Application configuration

    In production, add more checks:
    - Celery workers
    - External APIs
    - Disk space
    """
    from app.database import engine
    from app.utils.cache import redis_client

    health_status = {
        "status": "healthy",
        "environment": settings.ENV,
        "checks": {
            "database": "unknown",
            "cache": "unknown",
        },
    }

    # Check database
    try:
        async with engine.connect():
            health_status["checks"]["database"] = "healthy"
    except Exception as e:
        health_status["checks"]["database"] = f"unhealthy: {str(e)}"
        health_status["status"] = "unhealthy"

    # Check Redis
    try:
        await redis_client.ping()
        health_status["checks"]["cache"] = "healthy"
    except Exception as e:
        health_status["checks"]["cache"] = f"unhealthy: {str(e)}"
        health_status["status"] = "unhealthy"

    return health_status


# API Info endpoint
@app.get("/info", tags=["Info"])
async def api_info() -> dict:
    """
    API information and statistics.

    Returns metadata about the API.
    """
    return {
        "app_name": settings.APP_NAME,
        "version": settings.VERSION,
        "environment": settings.ENV,
        "debug_mode": settings.DEBUG,
        "endpoints": {
            "auth": "/auth/*",
            "tasks": "/tasks/*",
            "users": "/users/*",
            "teams": "/teams/*",
        },
        "documentation": {
            "swagger": "/docs",
            "redoc": "/redoc",
            "openapi": "/openapi.json",
        },
    }


if __name__ == "__main__":
    import uvicorn

    # Run with: python -m app.main
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )
