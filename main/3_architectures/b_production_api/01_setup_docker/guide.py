"""
Production API - Module 01: Docker Setup
=========================================

Learn Docker for production deployments:
- Docker fundamentals
- Dockerfile best practices
- docker-compose for multi-container apps
- Environment configuration
- Development vs Production setups

Prerequisites: All previous layers
Time: 2-3 hours
"""


### 1: DOCKER FUNDAMENTALS

print("DOCKER FUNDAMENTALS")
print("""
Docker packages applications with their dependencies into containers.

Key concepts:
  - Image: Blueprint for containers (like a class)
  - Container: Running instance of an image (like an object)
  - Dockerfile: Recipe to build an image
  - docker-compose: Tool to define multi-container applications

Benefits:
  ✓ Consistent environments (dev = staging = production)
  ✓ Easy deployment and scaling
  ✓ Isolation between applications
  ✓ Version control for infrastructure

Common commands:
  docker build -t myapp:latest .        # Build image
  docker run -p 8000:8000 myapp         # Run container
  docker ps                              # List running containers
  docker logs <container-id>             # View logs
  docker exec -it <container> bash       # Shell into container
  docker-compose up                      # Start all services
  docker-compose down                    # Stop all services
""")


### 2: DOCKERFILE EXAMPLE

print("DOCKERFILE - Python FastAPI Application")
dockerfile_content = '''# Dockerfile for FastAPI application

# Use official Python runtime as base image
FROM python:3.11-slim

# Set working directory in container
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1 \\
    PYTHONDONTWRITEBYTECODE=1 \\
    PIP_NO_CACHE_DIR=1 \\
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    postgresql-client \\
    && rm -rf /var/lib/apt/lists/*

# Copy dependency files
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user for security
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \\
    CMD python -c "import requests; requests.get('http://localhost:8000/health')"

# Start application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
'''

print(dockerfile_content)

print("""
Dockerfile best practices:
  1. Use specific base image versions (python:3.11-slim, not :latest)
  2. Set environment variables early
  3. Copy requirements.txt before code (leverage Docker cache)
  4. Use multi-stage builds for smaller images
  5. Run as non-root user for security
  6. Add health checks
  7. Use .dockerignore to exclude unnecessary files
""")


### 3: DOCKER-COMPOSE EXAMPLE

print("DOCKER-COMPOSE - Multi-Container Setup")
compose_content = '''# docker-compose.yml
version: '3.8'

services:
  # FastAPI application
  api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: fastapi_app
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/appdb
      - REDIS_URL=redis://redis:6379/0
      - ENV=development
    volumes:
      - ./app:/app/app  # Hot reload in development
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

  # PostgreSQL database
  db:
    image: postgres:15-alpine
    container_name: postgres_db
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=appdb
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Redis for caching and Celery
  redis:
    image: redis:7-alpine
    container_name: redis_cache
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes

  # Celery worker for background tasks
  celery_worker:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: celery_worker
    command: celery -A app.celery_app worker --loglevel=info
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/appdb
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis
    volumes:
      - ./app:/app/app

  # Celery Beat for scheduled tasks
  celery_beat:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: celery_beat
    command: celery -A app.celery_app beat --loglevel=info
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/appdb
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis
    volumes:
      - ./app:/app/app

volumes:
  postgres_data:
  redis_data:

networks:
  default:
    name: app_network
'''

print(compose_content)

print("""
docker-compose benefits:
  - Define all services in one file
  - Start entire stack with one command
  - Automatic networking between containers
  - Volume management
  - Service dependencies

Usage:
  docker-compose up -d           # Start in background
  docker-compose down            # Stop and remove containers
  docker-compose logs -f api     # Follow logs for api service
  docker-compose ps              # List running services
  docker-compose exec api bash   # Shell into api container
""")


### 4: ENVIRONMENT CONFIGURATION

print("ENVIRONMENT CONFIGURATION")
env_example = '''# .env.example - Template for environment variables

# Application
ENV=development
DEBUG=True
SECRET_KEY=your-secret-key-here-change-in-production
API_VERSION=v1

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/appdb
DB_POOL_SIZE=20
DB_MAX_OVERFLOW=0

# Redis
REDIS_URL=redis://localhost:6379/0

# Celery
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000

# Logging
LOG_LEVEL=INFO

# External APIs
EXTERNAL_API_KEY=your-api-key
EXTERNAL_API_URL=https://api.example.com
'''

print(env_example)

config_py = '''
# app/config.py - Configuration management

from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    # App
    env: str = "development"
    debug: bool = False
    secret_key: str
    api_version: str = "v1"

    # Database
    database_url: str
    db_pool_size: int = 20
    db_max_overflow: int = 0

    # Redis
    redis_url: str

    # Celery
    celery_broker_url: str
    celery_result_backend: str

    # CORS
    allowed_origins: list[str] = ["http://localhost:3000"]

    # Logging
    log_level: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


# Usage in your app:
# from app.config import get_settings
# settings = get_settings()
# print(settings.database_url)
'''

print("\nConfiguration management (app/config.py):")
print(config_py)

print("""
Environment configuration best practices:
  1. Never commit .env files (add to .gitignore)
  2. Provide .env.example as template
  3. Use pydantic-settings for validation
  4. Different configs for dev/staging/production
  5. Use secrets management in production (AWS Secrets, etc.)
  6. Validate all required settings on startup
""")


### 5: DOCKERIGNORE

print(".dockerignore - Exclude Files from Build")
dockerignore_content = '''# .dockerignore

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/

# Testing
.pytest_cache/
.coverage
htmlcov/
*.cover

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# Git
.git/
.gitignore

# Docker
Dockerfile
docker-compose.yml
.dockerignore

# Documentation
*.md
docs/

# Logs
*.log
logs/

# Environment
.env
.env.*

# OS
.DS_Store
Thumbs.db
'''

print(dockerignore_content)

print("""
.dockerignore reduces image size and build time by excluding:
  - Development dependencies
  - Test files
  - Documentation
  - IDE configurations
  - Git history
  - Log files
""")


### 6: MULTI-STAGE BUILD

print("MULTI-STAGE BUILD - Optimized Production Images")
multistage_dockerfile = '''# Dockerfile.multistage - Optimized for production

# Stage 1: Builder
FROM python:3.11-slim AS builder

WORKDIR /app

# Install build dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    postgresql-dev \\
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt


# Stage 2: Runtime
FROM python:3.11-slim

WORKDIR /app

# Copy Python dependencies from builder
COPY --from=builder /root/.local /root/.local

# Install only runtime dependencies
RUN apt-get update && apt-get install -y \\
    postgresql-client \\
    && rm -rf /var/lib/apt/lists/*

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Make sure scripts in .local are usable
ENV PATH=/root/.local/bin:$PATH

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
'''

print(multistage_dockerfile)

print("""
Multi-stage builds:
  - Separate build and runtime stages
  - Smaller final image (no build tools)
  - Faster deployments
  - More secure (fewer attack surfaces)

Image size comparison:
  - Single stage: ~1.2 GB
  - Multi-stage: ~200 MB
""")


### 7: PRODUCTION SETUP

print("PRODUCTION DOCKER SETUP")
prod_compose = '''# docker-compose.prod.yml - Production configuration

version: '3.8'

services:
  api:
    build:
      context: .
      dockerfile: Dockerfile.multistage
    restart: always
    ports:
      - "8000:8000"
    environment:
      - ENV=production
      - DEBUG=False
    env_file:
      - .env.production
    depends_on:
      - db
      - redis
    command: gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  db:
    image: postgres:15-alpine
    restart: always
    environment:
      - POSTGRES_USER=${POSTGRES_USER}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
      - POSTGRES_DB=${POSTGRES_DB}
    volumes:
      - postgres_prod_data:/var/lib/postgresql/data
    # Don't expose ports in production (use internal network)

  redis:
    image: redis:7-alpine
    restart: always
    command: redis-server --requirepass ${REDIS_PASSWORD}
    volumes:
      - redis_prod_data:/data

  nginx:
    image: nginx:alpine
    restart: always
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
    depends_on:
      - api

volumes:
  postgres_prod_data:
  redis_prod_data:
'''

print(prod_compose)

print("""
Production differences:
  - restart: always (auto-restart on failure)
  - Use gunicorn with multiple workers
  - Don't expose database ports
  - Add nginx reverse proxy
  - Use health checks
  - SSL/TLS certificates
  - Secrets from environment files
  - Logging to external services
  - Monitoring and metrics
""")


# EXERCISES

print("EXERCISES - TRY IT YOURSELF!")
print("""
1. Create a Dockerfile for your Python application
2. Set up docker-compose with PostgreSQL
3. Add Redis to your docker-compose setup
4. Create multi-stage Dockerfile
5. Configure environment variables properly

Challenge:
  Build a complete production-ready setup:
  - Multi-stage Dockerfile
  - docker-compose with API, DB, Redis, Nginx
  - Environment configuration
  - Health checks for all services
  - Volume mounts for persistence
  - SSL/TLS support
  - Automated backups
""")


# SUMMARY

print("MODULE SUMMARY")
print("""
✅ What you learned:
   1. Docker fundamentals (images, containers)
   2. Writing Dockerfiles with best practices
   3. Multi-container apps with docker-compose
   4. Environment configuration
   5. Multi-stage builds for optimization
   6. Production deployment patterns
📚 Next: 02_fastapi_core/ - Building APIs with FastAPI!

💡 Pro tips:
   - Use specific image versions
   - Run as non-root user
   - Add health checks
   - Use .dockerignore
   - Multi-stage builds for production
   - Never commit secrets
   - Use docker-compose for local development

🔐 Security checklist:
   - Run as non-root user
   - Use secrets management
   - Scan images for vulnerabilities
   - Keep base images updated
   - Minimize image size
   - Don't expose unnecessary ports
""")


def main() -> None:
    """Main function."""
    print("\n🐍 Production API 01: Docker Setup")

if __name__ == "__main__":
    main()
