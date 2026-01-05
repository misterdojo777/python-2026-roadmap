"""
State Management & Advanced Patterns - Lesson 5
================================================

Master state management, caching, connections, and production patterns.

🎯 Learning Objectives:
  ✓ Understand state management in classes
  ✓ Understand connection pooling and lifecycle
  ✓ Understand caching patterns
  ✓ See state validation patterns
  ✓ Production frameworks (SQLAlchemy, async patterns)

⏱️ Time: 40 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-4 (Classes, Methods, Patterns)
"""

from typing import ClassVar, Dict, Any, Optional
from enum import Enum
from abc import ABC, abstractmethod
import time


# ============================================================================
# CHECKPOINT 1: State as Enums
# ============================================================================
"""
State = current condition of an object.

Use Enums for states to prevent invalid values.

Example: Order states: pending → processing → shipped → delivered
"""

class OrderState(Enum):
    """Valid states for an order."""
    PENDING = "pending"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class Order:
    """Order with state management."""
    
    def __init__(self, order_id: str, item: str) -> None:
        self.order_id = order_id
        self.item = item
        self.state = OrderState.PENDING
    
    def process(self) -> None:
        """Move from pending to processing."""
        if self.state != OrderState.PENDING:
            raise ValueError(f"Can only process pending orders, got {self.state}")
        self.state = OrderState.PROCESSING
    
    def ship(self) -> None:
        """Move from processing to shipped."""
        if self.state != OrderState.PROCESSING:
            raise ValueError(f"Can only ship processing orders, got {self.state}")
        self.state = OrderState.SHIPPED
    
    def deliver(self) -> None:
        """Move from shipped to delivered."""
        if self.state != OrderState.SHIPPED:
            raise ValueError(f"Can only deliver shipped orders, got {self.state}")
        self.state = OrderState.DELIVERED


# 🎮 TRY IT: Select and run with Shift+Enter
order = Order("ORD-123", "Laptop")
print(f"Initial: {order.state.value}")  # pending

order.process()
print(f"After process: {order.state.value}")  # processing

order.ship()
print(f"After ship: {order.state.value}")  # shipped

order.deliver()
print(f"After deliver: {order.state.value}")  # delivered


# ============================================================================
# CHECKPOINT 2: Resource Lifecycle (Connection Pooling)
# ============================================================================
"""
Lifecycle = create → use → cleanup

Pattern: Store resources in __init__, cleanup in __del__ or context manager.

Real-world: database connections, file handles, network sockets.
"""

class DatabaseConnection:
    """Database connection with lifecycle management."""
    
    def __init__(self, host: str, port: int = 5432) -> None:
        self.host = host
        self.port = port
        self.is_connected = False
        self.connection_id = None
    
    def connect(self) -> None:
        """Open connection."""
        if self.is_connected:
            raise RuntimeError("Already connected!")
        
        # Simulate connection
        self.connection_id = f"conn_{id(self)}"
        self.is_connected = True
        print(f"✓ Connected to {self.host}:{self.port} (ID: {self.connection_id})")
    
    def query(self, sql: str) -> list:
        """Execute query."""
        if not self.is_connected:
            raise RuntimeError("Not connected! Call connect() first")
        
        print(f"→ Executing: {sql}")
        return ["result1", "result2"]
    
    def disconnect(self) -> None:
        """Close connection."""
        if not self.is_connected:
            raise RuntimeError("Not connected!")
        
        self.is_connected = False
        print(f"✗ Disconnected from {self.host}:{self.port}")
    
    def __del__(self) -> None:
        """Cleanup on deletion."""
        if self.is_connected:
            self.disconnect()


# 🎮 TRY IT: Select and run with Shift+Enter
conn = DatabaseConnection("localhost", 5432)
conn.connect()
conn.query("SELECT * FROM users")
conn.disconnect()


# ============================================================================
# CHECKPOINT 3: Context Manager Pattern (with/as)
# ============================================================================
"""
Context Manager = automatic cleanup with 'with' statement.

Methods:
  __enter__() → runs when entering 'with' block
  __exit__() → runs when leaving 'with' block (even on error!)

Perfect for: files, connections, transactions, locks.
"""

class ManagedConnection:
    """Database connection as context manager."""
    
    def __init__(self, host: str, port: int = 5432) -> None:
        self.host = host
        self.port = port
        self.is_connected = False
    
    def __enter__(self) -> "ManagedConnection":
        """Enter: connect."""
        print(f"[ENTER] Connecting to {self.host}:{self.port}")
        self.is_connected = True
        return self  # Return self so we can use 'as conn'
    
    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Exit: cleanup (always runs)."""
        print(f"[EXIT] Disconnecting from {self.host}:{self.port}")
        self.is_connected = False
        
        if exc_type is not None:
            print(f"[EXIT] Exception occurred: {exc_type.__name__}: {exc_val}")
    
    def query(self, sql: str) -> list:
        """Execute query."""
        if not self.is_connected:
            raise RuntimeError("Not connected!")
        return ["result1", "result2"]


# 🎮 TRY IT: Select and run with Shift+Enter
with ManagedConnection("localhost") as conn:
    print("Inside with block")
    result = conn.query("SELECT * FROM users")
    print(f"Query result: {result}")

print("After with block (connection closed)")


# ============================================================================
# CHECKPOINT 4: Connection Pool (Singleton + Resource Management)
# ============================================================================
"""
Connection Pool = reuse connections instead of creating new ones.

Benefits:
  ✓ Better performance (no overhead of creating connections)
  ✓ Resource efficiency (limited connections)
  ✓ Thread-safe (in production)

Real-world: SQLAlchemy, psycopg2 pool, asyncpg pool.
"""

class ConnectionPool:
    """Simple connection pool (singleton)."""
    
    _instance: ClassVar[Optional["ConnectionPool"]] = None
    
    def __init__(self, host: str, max_connections: int = 5) -> None:
        self.host = host
        self.max_connections = max_connections
        self._available: Dict[str, bool] = {}
        self._connections: Dict[str, Dict[str, Any]] = {}
        
        # Pre-create connections
        for i in range(max_connections):
            conn_id = f"conn_{i}"
            self._connections[conn_id] = {"id": conn_id, "host": host, "in_use": False}
            self._available[conn_id] = True
    
    @classmethod
    def get_instance(cls, host: str = "localhost") -> "ConnectionPool":
        """Get singleton pool."""
        if cls._instance is None:
            cls._instance = cls(host)
        return cls._instance
    
    def acquire(self) -> str:
        """Get available connection."""
        for conn_id, available in self._available.items():
            if available:
                self._available[conn_id] = False
                self._connections[conn_id]["in_use"] = True
                print(f"🟢 Acquired connection: {conn_id}")
                return conn_id
        
        raise RuntimeError("No available connections!")
    
    def release(self, conn_id: str) -> None:
        """Return connection to pool."""
        if conn_id not in self._connections:
            raise ValueError(f"Unknown connection: {conn_id}")
        
        self._available[conn_id] = True
        self._connections[conn_id]["in_use"] = False
        print(f"🔴 Released connection: {conn_id}")
    
    def get_status(self) -> Dict[str, int]:
        """Get pool statistics."""
        available = sum(1 for v in self._available.values() if v)
        in_use = self.max_connections - available
        return {"total": self.max_connections, "available": available, "in_use": in_use}


# 🎮 TRY IT: Select and run with Shift+Enter
pool = ConnectionPool.get_instance("localhost")

# Acquire connections
conn1 = pool.acquire()
conn2 = pool.acquire()

print(f"Pool status: {pool.get_status()}")  # total: 5, available: 3, in_use: 2

# Release connections
pool.release(conn1)
pool.release(conn2)

print(f"Pool status: {pool.get_status()}")  # total: 5, available: 5, in_use: 0


# ============================================================================
# CHECKPOINT 5: Caching Pattern
# ============================================================================
"""
Caching = store expensive computations.

Invalidation strategies:
    ✓ Time-based: cache expires after N seconds
    ✓ Manual: explicitly invalidate
    ✓ LRU: least recently used

Real-world: Redis, functools.lru_cache.
"""

class SimpleCacheEntry:
    """Cache entry with TTL (time to live)."""
    
    def __init__(self, value: Any, ttl_seconds: int = 60) -> None:
        self.value = value
        self.created_at = time.time()
        self.ttl = ttl_seconds
    
    def is_expired(self) -> bool:
        """Check if cache entry expired."""
        elapsed = time.time() - self.created_at
        return elapsed > self.ttl


class Cache:
    """Simple cache with TTL."""
    
    def __init__(self) -> None:
        self._cache: Dict[str, SimpleCacheEntry] = {}
    
    def set(self, key: str, value: Any, ttl_seconds: int = 60) -> None:
        """Store value in cache."""
        self._cache[key] = SimpleCacheEntry(value, ttl_seconds)
        print(f"💾 Cached: {key}")
    
    def get(self, key: str) -> Optional[Any]:
        """Retrieve from cache (if not expired)."""
        if key not in self._cache:
            print(f"❌ Cache miss: {key}")
            return None
        
        entry = self._cache[key]
        if entry.is_expired():
            print(f"⏰ Cache expired: {key}")
            del self._cache[key]
            return None
        
        print(f"✅ Cache hit: {key}")
        return entry.value
    
    def invalidate(self, key: str) -> None:
        """Manually invalidate cache entry."""
        if key in self._cache:
            del self._cache[key]
            print(f"🗑️ Invalidated: {key}")


# 🎮 TRY IT: Select and run with Shift+Enter
cache = Cache()

# Cache some data
cache.set("user:123", {"name": "Alice", "email": "alice@example.com"}, ttl_seconds=3)

# Hit cache (within TTL)
user = cache.get("user:123")  # ✅ Cache hit
print(f"User: {user}")

# Miss after expiration
print("Waiting 4 seconds for cache to expire...")
time.sleep(4)
user = cache.get("user:123")  # ⏰ Cache expired
print(f"User after expiration: {user}")


# ============================================================================
# CHECKPOINT 6: Repository Pattern (Data Access Abstraction)
# ============================================================================
"""
Repository = abstract data access layer.

Benefits:
  ✓ Decouple business logic from database
  ✓ Easy to switch backends (SQL → NoSQL)
  ✓ Mockable for testing

Used in: SQLAlchemy 2.0, FastAPI repositories (with Pydantic v2).
"""

class User:
    """Simple user model."""
    def __init__(self, id: int, name: str, email: str) -> None:
        self.id = id
        self.name = name
        self.email = email
    
    def __repr__(self) -> str:
        return f"User({self.id}, {self.name}, {self.email})"


class UserRepository(ABC):
    """Abstract: all user repositories must implement these."""
    
    @abstractmethod
    def find_by_id(self, user_id: int) -> Optional[User]:
        pass
    
    @abstractmethod
    def save(self, user: User) -> None:
        pass
    
    @abstractmethod
    def delete(self, user_id: int) -> None:
        pass


class InMemoryUserRepository(UserRepository):
    """Concrete: in-memory implementation (for testing)."""
    
    def __init__(self) -> None:
        self._users: Dict[int, User] = {}
    
    def find_by_id(self, user_id: int) -> Optional[User]:
        return self._users.get(user_id)
    
    def save(self, user: User) -> None:
        self._users[user.id] = user
    
    def delete(self, user_id: int) -> None:
        if user_id in self._users:
            del self._users[user_id]


class SQLUserRepository(UserRepository):
    """Concrete: SQL database (production)."""
    
    def find_by_id(self, user_id: int) -> Optional[User]:
        # In real code: query database
        print(f"[SQL] SELECT * FROM users WHERE id={user_id}")
        return User(user_id, "Alice", "alice@example.com")
    
    def save(self, user: User) -> None:
        print(f"[SQL] INSERT/UPDATE users SET name={user.name}, email={user.email}")
    
    def delete(self, user_id: int) -> None:
        print(f"[SQL] DELETE FROM users WHERE id={user_id}")


# 🎮 TRY IT: Select and run with Shift+Enter
# Use in-memory for testing
repo = InMemoryUserRepository()

user1 = User(1, "Alice", "alice@example.com")
repo.save(user1)

found = repo.find_by_id(1)
print(f"Found: {found}")  # User(1, Alice, alice@example.com)


# ============================================================================
# CHECKPOINT 7: Production Example - Session Manager with Cache & Pool
# ============================================================================
"""
Real-world: Session manager combining patterns.

Uses:
  ✓ Connection pooling (resource management)
  ✓ Caching (performance)
  ✓ State management (enum)
  ✓ Singleton (one manager per app)
"""

class SessionState(Enum):
    """Session states."""
    ACTIVE = "active"
    IDLE = "idle"
    EXPIRED = "expired"


class Session:
    """User session."""
    def __init__(self, session_id: str, user_id: int) -> None:
        self.session_id = session_id
        self.user_id = user_id
        self.state = SessionState.ACTIVE
        self.created_at = time.time()
        self.last_activity = time.time()
        self.timeout = 300  # 5 minutes
    
    def touch(self) -> None:
        """Update last activity time."""
        self.last_activity = time.time()
        print(f"📝 Session {self.session_id} touched")
    
    def is_expired(self) -> bool:
        """Check if session expired."""
        elapsed = time.time() - self.last_activity
        return elapsed > self.timeout


class SessionManager:
    """Singleton session manager."""
    
    _instance: ClassVar[Optional["SessionManager"]] = None
    
    def __init__(self) -> None:
        self._sessions: Dict[str, Session] = {}
        self._cache = Cache()
    
    @classmethod
    def get_instance(cls) -> "SessionManager":
        """Get singleton."""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    def create_session(self, session_id: str, user_id: int) -> Session:
        """Create new session."""
        session = Session(session_id, user_id)
        self._sessions[session_id] = session
        self._cache.set(f"session:{session_id}", session)
        print(f"🆕 Created session {session_id} for user {user_id}")
        return session
    
    def get_session(self, session_id: str) -> Optional[Session]:
        """Get session (from cache)."""
        session = self._cache.get(f"session:{session_id}")
        
        if session and session.is_expired():
            session.state = SessionState.EXPIRED
            print(f"⏰ Session {session_id} expired")
            return None
        
        if session:
            session.touch()
        
        return session


# 🎮 TRY IT: Select and run with Shift+Enter
mgr = SessionManager.get_instance()

# Create sessions
session1 = mgr.create_session("sess_123", 1)
session2 = mgr.create_session("sess_456", 2)

# Access from cache
s1 = mgr.get_session("sess_123")
print(f"Retrieved: {s1.session_id}")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
Build a database connection manager with:

1. Connection State Enum:
   - CLOSED, OPENING, OPEN, ERROR

2. DatabaseConnection class:
   - state: ConnectionState
   - connect() → CLOSED → OPEN
   - disconnect() → OPEN → CLOSED
   - retry logic: ERROR → OPENING → OPEN
   - Context manager support (__enter__, __exit__)

3. ConnectionPool:
   - Singleton pattern
   - acquire() → get connection or raise error
   - release(conn) → return to pool
   - get_statistics() → available, in_use, total

4. CachingRepository:
   - Caches queries for 30 seconds
   - Uses connection pool
   - Invalidate cache method

5. Test it:
   pool = ConnectionPool.get_instance()
   
   with pool.acquire() as conn:
       result = repo.find_by_id(1)
   
   print(pool.get_statistics())

💡 TIP: Combine connection state + pooling + caching!
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
STATE MANAGEMENT:
  ✓ Use Enums for valid states
  ✓ Validate state transitions
  ✓ Examples: Order (pending→shipped), Session (active→expired)

RESOURCE LIFECYCLE:
  ✓ __init__() → acquire
  ✓ use in code
  ✓ __exit__() or __del__() → release
  ✓ Use context managers (with/as)

CONNECTION POOLING:
  ✓ Reuse expensive resources
  ✓ Singleton pattern
  ✓ acquire() / release()
  ✓ Keep statistics

CACHING:
  ✓ Store expensive computations
  ✓ TTL (time-to-live) for expiration
  ✓ Manual invalidation option
  ✓ Hit/miss statistics

REPOSITORY PATTERN:
  ✓ Abstract data access
  ✓ Multiple backends (in-memory, SQL, NoSQL)
  ✓ Testable (mock repository)
  ✓ Decouple business logic

PRODUCTION FRAMEWORKS:
  ✓ SQLAlchemy: Session, Engine, ConnectionPool, state machine
  ✓ FastAPI: Dependency injection (acquire/release)
  ✓ Celery: Task state machine, connection pooling
  ✓ Async Python: asyncio context managers, connection pools
    ✓ SQLAlchemy 2.0: ORM queries, sessions, and caching patterns

NEXT: Advanced topics - async/await, type hints, testing
"""


# ============================================================================
# This block only runs when you execute: python 05_state_management.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 05_state_management.py - State Management Demonstration")
    print("=" * 70)
    
    # Demo: Order state machine
    print("\n📦 Order State Machine:")
    order = Order("ORD-001", "Laptop")
    print(f"Initial: {order.state.value}")
    order.process()
    order.ship()
    order.deliver()
    print(f"Final: {order.state.value}")
    
    # Demo: Connection pool
    print("\n🗄️ Connection Pool:")
    pool = ConnectionPool.get_instance("localhost")
    c1 = pool.acquire()
    c2 = pool.acquire()
    print(f"Status: {pool.get_status()}")
    pool.release(c1)
    print(f"After release: {pool.get_status()}")
    
    # Demo: Session manager
    print("\n👤 Session Manager:")
    mgr = SessionManager.get_instance()
    mgr.create_session("sess_user1", 1)
    mgr.get_session("sess_user1")
