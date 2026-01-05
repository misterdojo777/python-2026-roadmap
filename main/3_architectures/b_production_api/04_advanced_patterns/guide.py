"""
Production API - Module 04: Advanced Patterns
==============================================

Advanced production API patterns:
- Authentication (JWT)
- Authorization (permissions, RBAC)
- Middleware
- CORS configuration
- Rate limiting
- Caching patterns

Prerequisites: Docker + FastAPI + Database modules
Time: 2-3 hours
"""

print("ADVANCED API PATTERNS")
# AUTHENTICATION WITH JWT

print("""
JWT (JSON Web Token) Authentication:
  - Stateless authentication
  - Token contains user claims
  - Signed to prevent tampering
  - Expires after set time

Dependencies:
  pip install python-jose[cryptography] passlib[bcrypt] python-multipart
""")

auth_example = '''
# app/auth.py
from datetime import datetime, timedelta
from typing import Annotated

from fastapi import Depend, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel

# Configuration
SECRET_KEY = "your-secret-key-here-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class Token(BaseModel):
    """Token response model."""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Token payload data."""
    username: str | None = None


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash."""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hash password."""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """Create JWT access token."""
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    """Get current user from JWT token."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except JWTError:
        raise credentials_exception

    # Get user from database
    user = await get_user_by_username(username=token_data.username)
    if user is None:
        raise credentials_exception
    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)]
) -> User:
    """Get current active user."""
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


# Login endpoint
@app.post("/token", response_model=Token)
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
) -> Token:
    """Login and get access token."""
    user = await authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")


# Protected endpoint
@app.get("/users/me")
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_active_user)]
) -> User:
    """Get current user info (protected endpoint)."""
    return current_user
'''

print(auth_example)

# MIDDLEWARE

print("MIDDLEWARE - Request/Response Processing")
middleware_example = '''
# app/middleware.py
import time
from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware

app = FastAPI()


# Timing middleware
class TimingMiddleware(BaseHTTPMiddleware):
    """Log request processing time."""

    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        print(f"{request.method} {request.url.path} - {process_time:.3f}s")
        return response


# Logging middleware
class LoggingMiddleware(BaseHTTPMiddleware):
    """Log all requests."""

    async def dispatch(self, request: Request, call_next):
        print(f"Request: {request.method} {request.url}")
        response = await call_next(request)
        print(f"Response: {response.status_code}")
        return response


# Error handling middleware
class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    """Catch and log all errors."""

    async def dispatch(self, request: Request, call_next):
        try:
            return await call_next(request)
        except Exception as e:
            print(f"Error: {str(e)}")
            return JSONResponse(
                status_code=500,
                content={"detail": "Internal server error"}
            )


# Add middleware
app.add_middleware(TimingMiddleware)
app.add_middleware(LoggingMiddleware)
app.add_middleware(ErrorHandlingMiddleware)
'''

print(middleware_example)

# CORS

print("CORS - Cross-Origin Resource Sharing")
cors_example = '''
# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS configuration
origins = [
    "http://localhost:3000",  # React dev server
    "http://localhost:8080",  # Vue dev server
    "https://myapp.com",      # Production domain
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # or ["*"] for all origins (not recommended)
    allow_credentials=True,
    allow_methods=["*"],  # or ["GET", "POST", "PUT", "DELETE"]
    allow_headers=["*"],  # or specific headers
)
'''

print(cors_example)

print("""
CORS best practices:
  - Never use ["*"] in production
  - Whitelist specific origins
  - Use environment variables for origins
  - Be specific with methods and headers
  - allow_credentials=True only if needed
""")

# RATE LIMITING

print("RATE LIMITING - Protect Against Abuse")
rate_limit_example = '''
# app/rate_limit.py
from fastapi import Request, HTTPException
from collections import defaultdict
from datetime import datetime, timedelta

class RateLimiter:
    """Simple in-memory rate limiter."""

    def __init__(self, requests: int = 100, window: int = 60):
        """Initialize rate limiter.

        Args:
            requests: Max requests per window
            window: Time window in seconds
        """
        self.requests = requests
        self.window = window
        self.clients: dict[str, list[datetime]] = defaultdict(list)

    def is_allowed(self, client_id: str) -> bool:
        """Check if client is allowed to make request."""
        now = datetime.now()
        cutoff = now - timedelta(seconds=self.window)

        # Remove old requests
        self.clients[client_id] = [
            req_time for req_time in self.clients[client_id]
            if req_time > cutoff
        ]

        # Check limit
        if len(self.clients[client_id]) >= self.requests:
            return False

        # Add new request
        self.clients[client_id].append(now)
        return True


# Rate limiter instance
rate_limiter = RateLimiter(requests=100, window=60)


def rate_limit(request: Request):
    """Rate limit dependency."""
    client_id = request.client.host
    if not rate_limiter.is_allowed(client_id):
        raise HTTPException(
            status_code=429,
            detail="Too many requests. Please try again later."
        )


# Use in endpoint
@app.get("/api/data", dependencies=[Depends(rate_limit)])
async def get_data():
    return {"data": "protected by rate limit"}
'''

print(rate_limit_example)

print("""
Production rate limiting:
  - Use Redis for distributed rate limiting
  - Different limits for different endpoints
  - User-based limits (after authentication)
  - IP-based limits (for public endpoints)
  - Return Retry-After header
  - Consider using slowapi or fastapi-limiter libraries
""")

# CACHING

print("CACHING - Improve Performance")
cache_example = '''
# app/cache.py
from functools import wraps
import json
from typing import Callable
import aioredis

# Redis connection
redis = aioredis.from_url("redis://localhost")


def cache(expire: int = 300):
    """Cache decorator for async functions.

    Args:
        expire: Cache expiration in seconds
    """
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Create cache key
            key = f"{func.__name__}:{str(args)}:{str(kwargs)}"

            # Try to get from cache
            cached = await redis.get(key)
            if cached:
                return json.loads(cached)

            # Call function
            result = await func(*args, **kwargs)

            # Store in cache
            await redis.setex(key, expire, json.dumps(result))

            return result
        return wrapper
    return decorator


# Usage
@cache(expire=300)  # Cache for 5 minutes
async def get_expensive_data(user_id: int) -> dict:
    """Expensive operation that should be cached."""
    # Simulate expensive operation
    await asyncio.sleep(2)
    return {"user_id": user_id, "data": "expensive"}


# Cache invalidation
async def invalidate_user_cache(user_id: int):
    """Invalidate cache for user."""
    pattern = f"get_expensive_data:({user_id},)*"
    keys = await redis.keys(pattern)
    if keys:
        await redis.delete(*keys)
'''

print(cache_example)

print("""
Caching strategies:
  1. Cache-aside: App checks cache, then DB
  2. Write-through: Write to cache and DB
  3. Write-behind: Write to cache, async to DB
  4. Refresh-ahead: Refresh before expiration

Caching best practices:
  - Cache expensive operations
  - Set appropriate expiration times
  - Implement cache invalidation
  - Monitor cache hit rates
  - Use Redis for production
  - Consider cache stampede protection
""")

# PERMISSIONS AND RBAC

print("PERMISSIONS - Role-Based Access Control")
rbac_example = '''
# app/permissions.py
from enum import Enum
from fastapi import Depends, HTTPException, status

class Role(str, Enum):
    """User roles."""
    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


class Permission(str, Enum):
    """Permissions."""
    READ = "read"
    WRITE = "write"
    DELETE = "delete"


# Role permissions mapping
ROLE_PERMISSIONS = {
    Role.ADMIN: [Permission.READ, Permission.WRITE, Permission.DELETE],
    Role.USER: [Permission.READ, Permission.WRITE],
    Role.GUEST: [Permission.READ],
}


def require_permission(permission: Permission):
    """Dependency to check if user has permission."""
    async def permission_checker(
        current_user: User = Depends(get_current_active_user)
    ):
        user_permissions = ROLE_PERMISSIONS.get(current_user.role, [])
        if permission not in user_permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
        return current_user
    return permission_checker


def require_role(role: Role):
    """Dependency to check if user has role."""
    async def role_checker(
        current_user: User = Depends(get_current_active_user)
    ):
        if current_user.role != role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Requires {role} role"
            )
        return current_user
    return role_checker


# Usage in endpoints
@app.delete("/tasks/{task_id}", dependencies=[Depends(require_permission(Permission.DELETE))])
async def delete_task(task_id: int):
    """Delete task (requires DELETE permission)."""
    pass


@app.get("/admin/users", dependencies=[Depends(require_role(Role.ADMIN))])
async def list_all_users():
    """List all users (admin only)."""
    pass
'''

print(rbac_example)

# SUMMARY

print("MODULE SUMMARY")
print("""
✅ What you learned:
   1. JWT authentication
   2. Middleware patterns
   3. CORS configuration
   4. Rate limiting
   5. Caching strategies
   6. Role-based access control (RBAC)
📚 Next: 05_testing_deployment/ - Testing and CI/CD!

💡 Pro tips:
   - Store secrets in environment variables
   - Use strong SECRET_KEY (generate with secrets.token_urlsafe())
   - Implement token refresh mechanism
   - Rate limit by user after auth
   - Cache at multiple levels
   - Use Redis for distributed systems
   - Monitor middleware performance
   - Implement proper RBAC early

🔐 Security checklist:
   - HTTPS in production
   - Secure cookie flags
   - CORS properly configured
   - Rate limiting on all endpoints
   - Input validation
   - SQL injection protection (ORM)
   - XSS protection
   - CSRF protection for forms
""")


def main() -> None:
    """Main function."""
    print("\n🐍 Production API 04: Advanced Patterns")

if __name__ == "__main__":
    main()
