"""
Production API - Module 06: Background Jobs with Celery
========================================================

Async task processing with Celery:
- Celery setup with Redis
- Task definition and execution
- Periodic tasks (Celery Beat)
- Task monitoring
- Error handling and retries

Prerequisites: All previous Production API modules
Time: 2-3 hours
"""

print("BACKGROUND JOBS WITH CELERY")
# CELERY SETUP

print("""
Celery: Distributed task queue for async processing

Use cases:
  - Email sending
  - Report generation
  - Data processing
  - Scheduled tasks
  - Long-running operations

Install:
  pip install celery[redis] flower
""")

celery_config = '''
# app/celery_app.py
from celery import Celery
from celery.schedules import crontab

# Create Celery instance
celery_app = Celery(
    "app",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
)

# Configuration
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 minutes
    task_soft_time_limit=25 * 60,  # 25 minutes
    worker_prefetch_multiplier=1,  # Process one task at a time
    worker_max_tasks_per_child=1000,  # Restart after 1000 tasks
)

# Auto-discover tasks
celery_app.autodiscover_tasks(["app.tasks"])

# Periodic tasks (Celery Beat)
celery_app.conf.beat_schedule = {
    "cleanup-old-data": {
        "task": "app.tasks.cleanup_old_data",
        "schedule": crontab(hour=2, minute=0),  # 2 AM daily
    },
    "generate-daily-report": {
        "task": "app.tasks.generate_daily_report",
        "schedule": crontab(hour=9, minute=0),  # 9 AM daily
    },
    "check-api-health": {
        "task": "app.tasks.check_api_health",
        "schedule": 60.0,  # Every minute
    },
}
'''

print(celery_config)

# TASK DEFINITION

print("DEFINING TASKS")
tasks_example = '''
# app/tasks.py
import asyncio
from celery import Task
from app.celery_app import celery_app
from app.database import AsyncSessionLocal
from app.email import send_email


@celery_app.task(name="send_welcome_email")
def send_welcome_email(user_id: int, email: str) -> dict[str, str]:
    """Send welcome email to new user."""
    try:
        send_email(
            to=email,
            subject="Welcome!",
            body=f"Welcome user {user_id}!"
        )
        return {"status": "sent", "email": email}
    except Exception as e:
        return {"status": "error", "error": str(e)}


@celery_app.task(name="process_large_file", bind=True)
def process_large_file(self: Task, file_path: str) -> dict[str, int]:
    """Process large file with progress updates."""
    total_lines = 10000  # Example
    processed = 0

    for line_num in range(total_lines):
        # Process line
        processed += 1

        # Update progress every 1000 lines
        if line_num % 1000 == 0:
            self.update_state(
                state="PROGRESS",
                meta={"current": processed, "total": total_lines}
            )

    return {"processed": processed, "total": total_lines}


@celery_app.task(name="generate_report", bind=True, max_retries=3)
def generate_report(self: Task, report_type: str) -> str:
    """Generate report with retry logic."""
    try:
        # Generate report logic
        report_path = f"/reports/{report_type}_{datetime.now()}.pdf"
        # ... report generation ...
        return report_path
    except Exception as exc:
        # Retry with exponential backoff
        raise self.retry(exc=exc, countdown=2 ** self.request.retries)


# Async task
@celery_app.task(name="async_database_operation")
def async_database_operation(user_id: int) -> dict[str, Any]:
    """Run async database operation in Celery."""
    async def _operation():
        async with AsyncSessionLocal() as db:
            user = await db.get(User, user_id)
            # ... database operations ...
            await db.commit()
            return {"user_id": user_id, "status": "completed"}

    return asyncio.run(_operation())


# Scheduled task
@celery_app.task(name="cleanup_old_data")
def cleanup_old_data() -> dict[str, int]:
    """Clean up old data (scheduled daily)."""
    deleted_count = 0
    # ... cleanup logic ...
    return {"deleted": deleted_count}
'''

print(tasks_example)

# CALLING TASKS

print("CALLING TASKS FROM FASTAPI")
calling_tasks = '''
# app/routers/tasks.py
from fastapi import APIRouter, BackgroundTasks
from app.tasks import send_welcome_email, process_large_file

router = APIRouter()


@router.post("/users/register")
async def register_user(user: UserCreate):
    """Register user and send welcome email asynchronously."""
    # Create user in database
    new_user = await create_user(user)

    # Queue email task (non-blocking)
    send_welcome_email.delay(new_user.id, new_user.email)

    return {"id": new_user.id, "message": "User created, email queued"}


@router.post("/files/process")
async def process_file(file_path: str):
    """Process file asynchronously and return task ID."""
    # Queue processing task
    task = process_large_file.delay(file_path)

    return {
        "task_id": task.id,
        "status": "queued",
        "check_status_url": f"/tasks/{task.id}"
    }


@router.get("/tasks/{task_id}")
async def get_task_status(task_id: str):
    """Check task status."""
    from celery.result import AsyncResult

    task = AsyncResult(task_id, app=celery_app)

    if task.state == "PENDING":
        return {"status": "pending"}
    elif task.state == "PROGRESS":
        return {
            "status": "in_progress",
            "current": task.info.get("current", 0),
            "total": task.info.get("total", 1),
        }
    elif task.state == "SUCCESS":
        return {
            "status": "completed",
            "result": task.result
        }
    elif task.state == "FAILURE":
        return {
            "status": "failed",
            "error": str(task.info)
        }
    else:
        return {"status": task.state.lower()}
'''

print(calling_tasks)

print("""
Task execution methods:
  - .delay(args): Simple async call
  - .apply_async(): Advanced with options
  - .apply_async(countdown=60): Delay execution
  - .apply_async(eta=datetime): Schedule for specific time

Task options:
  - max_retries: Maximum retry attempts
  - default_retry_delay: Delay between retries
  - time_limit: Hard time limit
  - soft_time_limit: Soft time limit (raises exception)
  - bind=True: Access task instance (self)
""")

# CELERY BEAT (PERIODIC TASKS)

print("CELERY BEAT - Periodic Tasks")
beat_example = '''
# Start Celery worker
celery -A app.celery_app worker --loglevel=info

# Start Celery Beat (scheduler)
celery -A app.celery_app beat --loglevel=info

# Start both worker and beat (development only)
celery -A app.celery_app worker --beat --loglevel=info
'''

print(beat_example)

print("""
Scheduling patterns with crontab:
  - crontab(hour=0, minute=0): Daily at midnight
  - crontab(hour=9, minute=30): Daily at 9:30 AM
  - crontab(day_of_week=1): Every Monday
  - crontab(minute="*/15"): Every 15 minutes
  - crontab(hour="*/2"): Every 2 hours

Scheduling with intervals:
  - 60.0: Every 60 seconds
  - timedelta(hours=1): Every hour
  - timedelta(days=1): Every day
""")

# MONITORING WITH FLOWER

print("MONITORING - Flower Dashboard")
print("""
Flower: Web-based monitoring tool for Celery

Start Flower:
  celery -A app.celery_app flower

Access dashboard:
  http://localhost:5555

Features:
  - Real-time task monitoring
  - Worker status
  - Task history
  - Task revocation
  - Rate limiting
  - Task routing

Production setup:
  - Secure with authentication
  - Use reverse proxy (nginx)
  - Enable persistent storage
  - Set up alerting
""")

# ERROR HANDLING

print("ERROR HANDLING AND RETRIES")
error_handling = '''
# app/tasks.py
from celery import Task
from celery.exceptions import MaxRetriesExceededError


@celery_app.task(bind=True, max_retries=3, default_retry_delay=60)
def fetch_external_api(self: Task, url: str) -> dict:
    """Fetch data from external API with retries."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as exc:
        # Log error
        logger.error(f"API fetch failed: {exc}")

        try:
            # Retry with exponential backoff
            raise self.retry(
                exc=exc,
                countdown=2 ** self.request.retries,  # 2, 4, 8 seconds
            )
        except MaxRetriesExceededError:
            # All retries exhausted
            logger.error(f"Max retries exceeded for {url}")
            return {"error": "max_retries_exceeded"}


@celery_app.task(bind=True, autoretry_for=(Exception,), retry_backoff=True)
def auto_retry_task(self: Task) -> dict:
    """Task with automatic retry on any exception."""
    # Task logic here
    pass


# Error callback
@celery_app.task
def handle_task_error(task_id: str, error: str) -> None:
    """Handle task error (send alert, log, etc.)."""
    logger.error(f"Task {task_id} failed: {error}")
    # Send alert to monitoring system
'''

print(error_handling)

# SUMMARY

print("MODULE SUMMARY")
print("""
✅ What you learned:
   1. Celery setup with Redis
   2. Task definition and execution
   3. Periodic tasks with Celery Beat
   4. Task monitoring with Flower
   5. Error handling and retries
   6. Async database operations in tasks
📚 Next: 07_capstone_api/ - Complete production API!

💡 Pro tips:
   - Use Redis as broker (not RabbitMQ unless needed)
   - Keep tasks idempotent (safe to retry)
   - Set time limits to prevent hanging
   - Monitor task queue sizes
   - Use separate queues for priority
   - Log all task executions
   - Handle failures gracefully
   - Use exponential backoff for retries

🎯 Production checklist:
   - Multiple workers for scalability
   - Celery Beat for scheduled tasks
   - Flower for monitoring
   - Task result backend
   - Error tracking and alerting
   - Resource limits per worker
   - Dead letter queue
   - Task routing by priority
""")


def main() -> None:
    """Main function."""
    print("\n🐍 Production API 06: Background Jobs with Celery")

if __name__ == "__main__":
    main()
