# Task Manager - Proper Project Structure

This is the **IMPROVED** version of the task manager with proper multi-file structure.

## 📁 Project Structure

```
task_manager/                    # Package directory
├── __init__.py                  # Package exports
├── models.py                    # Data models (Task, Priority, Status)
├── exceptions.py                # Custom exceptions
├── storage.py                   # File persistence logic
└── cli.py                       # CLI interface

main.py                          # Entry point
task_manager.py                  # OLD single-file version (reference)
test_task_manager.py             # Tests for old version

tests/                           # NEW test structure (TODO)
├── test_models.py
├── test_storage.py
└── test_cli.py
```

## 🎯 Why This Structure?

### Old Version (task_manager.py)
❌ **403 lines in one file**
❌ Hard to test individual components
❌ Mixing concerns (models + storage + CLI)
❌ Difficult to reuse code

### New Version (task_manager/ package)
✅ **Each file < 200 lines**, focused on one thing
✅ Easy to test in isolation
✅ Clear separation of concerns
✅ Can import and reuse components

## 📚 Learning from This Structure

### 1. Package Organization

**task_manager/__init__.py**: Public API
```python
from task_manager import TaskStorage, Task, Priority

storage = TaskStorage()
task = storage.add_task("Learn Python", Priority.HIGH)
```

### 2. Separation of Concerns

Each module has ONE job:
- **models.py**: Data structures only
- **storage.py**: Persistence only
- **exceptions.py**: Error types only
- **cli.py**: User interface only

### 3. Dependency Flow

```
cli.py
  → storage.py
      → models.py
      → exceptions.py
```

Clean, one-direction dependencies.

### 4. Testability

```python
# Can test models independently
from task_manager.models import Task, Priority

task = Task(id=1, title="Test", ...)
assert task.is_completed() == False

# Can test storage without CLI
from task_manager.storage import TaskStorage

storage = TaskStorage("test.json")
storage.add_task("Test", Priority.LOW)
```

### 5. Type Safety

Every function has type hints:
```python
def add_task(self, title: str, priority: Priority) -> Task:
    ...
```

## 🚀 Using the New Structure

### As a CLI Tool

```bash
# Run directly
python main.py add "Task 1" --priority high
python main.py list

# Or make executable
chmod +x main.py
./main.py add "Task 2"
```

### As a Python Package

```python
from task_manager import TaskStorage, Priority

# Create storage
storage = TaskStorage("my_tasks.json")

# Add tasks programmatically
task1 = storage.add_task("Write code", Priority.HIGH)
task2 = storage.add_task("Write tests", Priority.MEDIUM)

# List tasks
for task in storage.list_tasks():
    print(task)

# Complete task
storage.complete_task(task1.id)
```

## 📖 File-by-File Breakdown

### models.py (Core Data)
- **Task**: dataclass with id, title, priority, status
- **Priority**: enum (LOW, MEDIUM, HIGH)
- **Status**: enum (PENDING, COMPLETED)
- **Methods**: to_dict(), from_dict(), mark_completed()

**Why separate?** Models should have NO dependencies. Pure data + validation.

### exceptions.py (Error Types)
- **TaskError**: Base exception
- **TaskNotFoundError**: Specific error with task_id
- **InvalidTaskError**: Validation errors
- **StorageError**: File I/O errors

**Why separate?** Shared across modules. Clear error hierarchy.

### storage.py (Persistence)
- **TaskStorage**: Manages JSON file
- **Methods**: add, get, list, update, delete, complete
- **Features**: Atomic writes, error handling, auto-increment IDs

**Why separate?** Can swap JSON for database without touching other code.

### cli.py (User Interface)
- **TaskManagerCLI**: Argparse-based interface
- **Subcommands**: add, list, complete, delete, show
- **Features**: Colored output, formatted display, error messages

**Why separate?** Could add web UI or API alongside CLI.

## 🎓 Key Lessons

### 1. Single Responsibility Principle (SRP)
Each module does ONE thing well.

### 2. Dependency Inversion
High-level code (CLI) depends on abstractions (storage interface), not concrete implementations.

### 3. Open/Closed Principle
Easy to extend (add new commands) without modifying existing code.

### 4. Code Reuse
```python
# Can use storage in other contexts
from task_manager import TaskStorage

# Web API
@app.post("/tasks")
def create_task(title: str):
    storage = TaskStorage()
    return storage.add_task(title, Priority.MEDIUM)

# GUI
class TaskManagerGUI:
    def __init__(self):
        self.storage = TaskStorage()
```

## 🔍 Compare with FastAPI Capstone

This structure mirrors production patterns:

| Task Manager | FastAPI Capstone |
|--------------|------------------|
| models.py    | app/models/      |
| storage.py   | app/database.py  |
| exceptions.py| (in models)      |
| cli.py       | app/routers/     |

**Same principles, different scale!**

## 📝 Next Steps

1. **Add more tests**: Create tests/ directory
2. **Add setup.py**: Make it pip-installable
3. **Add database**: Swap JSON for SQLite
4. **Add web UI**: FastAPI frontend using same storage
5. **Add features**: Tags, due dates, projects

## 💡 Remember

**Professional Python projects are NOT single files.**

Good structure makes code:
- **Easier to read** (find things quickly)
- **Easier to test** (isolate components)
- **Easier to extend** (add features without breaking existing code)
- **Easier to maintain** (fix bugs in one place)

This is what employers expect!
