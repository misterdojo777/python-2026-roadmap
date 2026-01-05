"""
Production API - Module 03: Database with SQLAlchemy 2.0
=========================================================

Master async database operations with SQLAlchemy 2.0:
- SQLAlchemy 2.0 async patterns
- Database models and relationships
- Sessions and transactions
- Migrations with Alembic
- Query patterns and optimization
- Connection pooling

Prerequisites: Docker + FastAPI modules
Time: 3-4 hours
"""

from datetime import datetime
from typing import AsyncGenerator

from sqlalchemy import String, Text, ForeignKey, select, func
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

### 1: SQLALCHEMY 2.0 FUNDAMENTALS

print("SQLALCHEMY 2.0 - Async ORM")
print("""
SQLAlchemy 2.0 introduces modern async patterns and type safety.

Key changes from 1.x:
  - Async/await throughout
  - Type hints with Mapped[]
  - Improved query syntax
  - Better relationship typing
  - DeclarativeBase for models

Database URL formats:
  # PostgreSQL async
  postgresql+asyncpg://user:pass@localhost/dbname

  # MySQL async
  mysql+aiomysql://user:pass@localhost/dbname

  # SQLite async
  sqlite+aiosqlite:///./test.db
""")


### 2: DATABASE MODELS

print("DATABASE MODELS - Defining Tables")

class Base(DeclarativeBase):
    """Base class for all models."""

    pass


class User(Base):
    """User model."""

    __tablename__ = "users"

    # Primary key
    id: Mapped[int] = mapped_column(primary_key=True)

    # Required fields
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))

    # Optional field
    full_name: Mapped[str | None] = mapped_column(String(100))

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    updated_at: Mapped[datetime | None] = mapped_column(onupdate=datetime.utcnow)

    # Relationships
    tasks: Mapped[list["Task"]] = relationship(back_populates="owner", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        """String representation."""
        return f"User(id={self.id}, username={self.username})"


class Task(Base):
    """Task model."""

    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Task data
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str | None] = mapped_column(Text)
    completed: Mapped[bool] = mapped_column(default=False)
    priority: Mapped[str] = mapped_column(String(20), default="medium")

    # Foreign key
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    updated_at: Mapped[datetime | None] = mapped_column(onupdate=datetime.utcnow)

    # Relationships
    owner: Mapped["User"] = relationship(back_populates="tasks")

    def __repr__(self) -> str:
        """String representation."""
        return f"Task(id={self.id}, title={self.title})"


print("""
SQLAlchemy 2.0 model patterns:

1. Mapped[type] for type hints:
   - Mapped[int]: Required integer
   - Mapped[str | None]: Optional string
   - Mapped[datetime]: Required datetime

2. mapped_column() for configuration:
   - primary_key=True
   - unique=True, index=True
   - default=value
   - ForeignKey("table.column")

3. Relationships:
   - Mapped[list["Task"]]: One-to-many
   - Mapped["User"]: Many-to-one
   - back_populates: Bi-directional reference
   - cascade: Deletion behavior

4. String types:
   - String(50): VARCHAR(50)
   - Text: Unlimited text
""")


### 3: DATABASE SETUP

print("DATABASE SETUP - Engine and Sessions")
# Database URL (use environment variable in production)
DATABASE_URL = "sqlite+aiosqlite:///./test.db"

# Create async engine
engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # Log SQL queries (disable in production)
    pool_size=20,  # Connection pool size
    max_overflow=0,  # Max overflow connections
)

# Create session factory
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,  # Don't expire objects after commit
)


async def init_db() -> None:
    """Initialize database (create tables)."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Dependency to get database session."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


print("""
Database setup components:

1. Engine:
   - create_async_engine(): Creates engine
   - echo=True: Log SQL queries
   - pool_size: Connection pool size
   - max_overflow: Extra connections

2. Session factory:
   - async_sessionmaker: Creates session factory
   - expire_on_commit=False: Keep objects after commit

3. Session dependency:
   - get_db(): FastAPI dependency
   - Automatic commit/rollback
   - Session cleanup in finally

4. Initialization:
   - init_db(): Create all tables
   - Use migrations (Alembic) in production
""")


### 4: CRUD OPERATIONS

print("CRUD OPERATIONS - Create, Read, Update, Delete")

# CREATE
async def create_user(db: AsyncSession, username: str, email: str, password_hash: str) -> User:
    """Create a new user."""
    user = User(username=username, email=email, password_hash=password_hash)
    db.add(user)
    await db.commit()
    await db.refresh(user)  # Load generated fields (id, timestamps)
    return user


# READ - Get by ID
async def get_user(db: AsyncSession, user_id: int) -> User | None:
    """Get user by ID."""
    result = await db.execute(select(User).where(User.id == user_id))
    return result.scalar_one_or_none()


# READ - Get by username
async def get_user_by_username(db: AsyncSession, username: str) -> User | None:
    """Get user by username."""
    result = await db.execute(select(User).where(User.username == username))
    return result.scalar_one_or_none()


# READ - List with pagination
async def list_users(db: AsyncSession, skip: int = 0, limit: int = 10) -> list[User]:
    """List users with pagination."""
    result = await db.execute(select(User).offset(skip).limit(limit))
    return list(result.scalars().all())


# UPDATE
async def update_user(db: AsyncSession, user_id: int, **kwargs: str | None) -> User | None:
    """Update user fields."""
    user = await get_user(db, user_id)
    if not user:
        return None

    for key, value in kwargs.items():
        if hasattr(user, key) and value is not None:
            setattr(user, key, value)

    await db.commit()
    await db.refresh(user)
    return user


# DELETE
async def delete_user(db: AsyncSession, user_id: int) -> bool:
    """Delete user by ID."""
    user = await get_user(db, user_id)
    if not user:
        return False

    await db.delete(user)
    await db.commit()
    return True


print("""
CRUD operation patterns:

CREATE:
  - Create model instance
  - db.add(instance)
  - await db.commit()
  - await db.refresh(instance)

READ:
  - result = await db.execute(select(Model).where(...))
  - scalar_one_or_none(): Single result or None
  - scalars().all(): List of results
  - first(): First result or None

UPDATE:
  - Get instance
  - Modify attributes
  - await db.commit()
  - await db.refresh(instance)

DELETE:
  - Get instance
  - await db.delete(instance)
  - await db.commit()
""")


### 5: QUERY PATTERNS

print("QUERY PATTERNS - Advanced Queries")

# Filtering
async def get_users_by_email_domain(db: AsyncSession, domain: str) -> list[User]:
    """Get users by email domain."""
    result = await db.execute(select(User).where(User.email.like(f"%@{domain}")))
    return list(result.scalars().all())


# Ordering
async def get_recent_tasks(db: AsyncSession, limit: int = 10) -> list[Task]:
    """Get recent tasks, ordered by creation date."""
    result = await db.execute(select(Task).order_by(Task.created_at.desc()).limit(limit))
    return list(result.scalars().all())


# Joins and relationships
async def get_user_with_tasks(db: AsyncSession, user_id: int) -> User | None:
    """Get user with tasks eagerly loaded."""
    from sqlalchemy.orm import selectinload

    result = await db.execute(
        select(User).where(User.id == user_id).options(selectinload(User.tasks))
    )
    return result.scalar_one_or_none()


# Aggregation
async def count_users(db: AsyncSession) -> int:
    """Count total users."""
    result = await db.execute(select(func.count()).select_from(User))
    return result.scalar_one()


async def count_tasks_by_user(db: AsyncSession, user_id: int) -> int:
    """Count tasks for a user."""
    result = await db.execute(select(func.count()).select_from(Task).where(Task.owner_id == user_id))
    return result.scalar_one()


# Multiple conditions
async def search_tasks(
    db: AsyncSession, query: str | None = None, completed: bool | None = None
) -> list[Task]:
    """Search tasks with multiple conditions."""
    stmt = select(Task)

    if query:
        stmt = stmt.where(Task.title.contains(query) | Task.description.contains(query))

    if completed is not None:
        stmt = stmt.where(Task.completed == completed)

    result = await db.execute(stmt)
    return list(result.scalars().all())


print("""
Query patterns:

1. Filtering:
   - .where(Model.field == value)
   - .where(Model.field.like("%pattern%"))
   - .where(Model.field.in_([1, 2, 3]))
   - .where(Model.field > value)

2. Ordering:
   - .order_by(Model.field)
   - .order_by(Model.field.desc())
   - .order_by(Model.field1, Model.field2)

3. Pagination:
   - .offset(skip).limit(limit)

4. Joins:
   - .join(OtherModel)
   - .options(selectinload(Model.relationship))
   - .options(joinedload(Model.relationship))

5. Aggregation:
   - func.count(), func.sum(), func.avg()
   - .group_by(Model.field)
   - .having(func.count() > 5)

6. Combining conditions:
   - & (AND): (cond1) & (cond2)
   - | (OR): (cond1) | (cond2)
   - ~ (NOT): ~cond
""")


### 6: TRANSACTIONS

print("TRANSACTIONS - Atomic Operations")

async def transfer_task(db: AsyncSession, task_id: int, from_user_id: int, to_user_id: int) -> bool:
    """Transfer task from one user to another (atomic operation)."""
    try:
        # Get task
        task = await db.get(Task, task_id)
        if not task or task.owner_id != from_user_id:
            return False

        # Get target user
        to_user = await db.get(User, to_user_id)
        if not to_user:
            return False

        # Update task owner
        task.owner_id = to_user_id
        task.updated_at = datetime.utcnow()

        # Commit transaction
        await db.commit()
        return True

    except Exception:
        await db.rollback()
        raise


async def create_user_with_tasks(
    db: AsyncSession, username: str, email: str, password_hash: str, task_titles: list[str]
) -> User:
    """Create user and multiple tasks in one transaction."""
    try:
        # Create user
        user = User(username=username, email=email, password_hash=password_hash)
        db.add(user)
        await db.flush()  # Get user.id without committing

        # Create tasks
        for title in task_titles:
            task = Task(title=title, owner_id=user.id)
            db.add(task)

        # Commit all changes
        await db.commit()
        await db.refresh(user)
        return user

    except Exception:
        await db.rollback()
        raise


print("""
Transaction patterns:

1. Automatic transactions:
   - FastAPI dependency handles commit/rollback
   - Commit on success, rollback on exception

2. Manual control:
   - await db.commit(): Commit transaction
   - await db.rollback(): Rollback changes
   - await db.flush(): Write to DB without committing

3. Atomic operations:
   - All changes succeed or all fail
   - Use for related operations
   - Critical for data consistency

4. Nested transactions:
   - Use savepoints for partial rollback
   - async with db.begin_nested():

Best practices:
  - Keep transactions short
  - Avoid external API calls in transactions
  - Handle exceptions properly
  - Use optimistic locking for conflicts
""")


### 7: ALEMBIC MIGRATIONS

print("ALEMBIC MIGRATIONS - Database Schema Management")
print("""
Alembic manages database schema changes over time.

Setup:
  pip install alembic
  alembic init alembic

Configuration (alembic.ini):
  sqlalchemy.url = postgresql://user:pass@localhost/dbname

Common commands:
  alembic revision --autogenerate -m "Add users table"
  alembic upgrade head
  alembic downgrade -1
  alembic current
  alembic history

Migration file structure:
  alembic/
    versions/
      001_add_users_table.py
      002_add_tasks_table.py
      003_add_priority_field.py

Example migration:
""")

migration_example = '''
"""Add priority field to tasks

Revision ID: 003
"""
from alembic import op
import sqlalchemy as sa


def upgrade() -> None:
    """Add priority column."""
    op.add_column(
        'tasks',
        sa.Column('priority', sa.String(20), nullable=False, server_default='medium')
    )
    op.create_index('idx_tasks_priority', 'tasks', ['priority'])


def downgrade() -> None:
    """Remove priority column."""
    op.drop_index('idx_tasks_priority', table_name='tasks')
    op.drop_column('tasks', 'priority')
'''

print(migration_example)

print("""
Migration best practices:
  - Always use migrations in production
  - Never modify old migrations
  - Test migrations on staging first
  - Keep migrations small and focused
  - Add data migrations when needed
  - Version control migrations
  - Review autogenerated migrations
  - Include rollback (downgrade) logic
""")


# EXERCISES

print("EXERCISES - TRY IT YOURSELF!")
print("""
1. Create a Blog model with posts and comments
2. Add many-to-many relationship (tags for tasks)
3. Implement soft delete (deleted_at field)
4. Add full-text search
5. Create database views with SQLAlchemy

Challenge:
  Build a complete e-commerce data model:
  - Users with addresses
  - Products with categories
  - Shopping cart
  - Orders with line items
  - Inventory tracking
  - Order history and status updates
  - All with proper relationships and indexes
""")


# SUMMARY

print("MODULE SUMMARY")
print("""
✅ What you learned:
   1. SQLAlchemy 2.0 async patterns
   2. Database models with Mapped[]
   3. Session management
   4. CRUD operations
   5. Advanced queries (joins, aggregation)
   6. Transactions
   7. Alembic migrations
📚 Next: 04_advanced_patterns/ - Middleware, auth, and more!

💡 Pro tips:
   - Use Mapped[] for type safety
   - eager load relationships (selectinload)
   - Index frequently queried fields
   - Keep transactions short
   - Use migrations for schema changes
   - Pool connections efficiently
   - Log slow queries
   - Use prepared statements (automatic)

🎯 Production checklist:
   - Connection pooling configured
   - Migrations tested
   - Indexes on foreign keys
   - Query optimization
   - Transaction isolation level
   - Database backups
   - Monitoring and alerting
   - Read replicas for scaling
""")


def main() -> None:
    """Main function."""
    print("\n🐍 Production API 03: Database with SQLAlchemy 2.0")
    print("\nNote: Install dependencies:")
    print("  pip install sqlalchemy[asyncio] aiosqlite asyncpg alembic")

if __name__ == "__main__":
    main()
