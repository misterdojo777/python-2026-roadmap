# Mini Project: Task Manager CLI

A complete, production-ready task manager CLI application that integrates all concepts from the Building Programs layer.

## 🎯 What You'll Learn

This project demonstrates:

1. **File I/O** - pathlib for cross-platform paths, JSON persistence
2. **Error Handling** - Custom exceptions, validation, error recovery
3. **Testing** - Comprehensive pytest suite with fixtures and parametrized tests
4. **Code Quality** - Type hints, SOLID principles, clean architecture
5. **CLI Tools** - argparse with subcommands, proper error messages

## 🏗️ Architecture

The application follows a **layered architecture** (SOLID principles):

```
┌─────────────────────────────────────┐
│         CLI Layer                   │  ← User interface
│    (TaskManagerCLI)                 │
├─────────────────────────────────────┤
│      Business Logic Layer           │  ← Core functionality
│    (TaskManager)                    │
├─────────────────────────────────────┤
│      Storage Layer                  │  ← Data persistence
│    (TaskStorage)                    │
├─────────────────────────────────────┤
│      Data Models                    │  ← Domain entities
│    (Task, Priority, Status)         │
└─────────────────────────────────────┘
```

### Key Design Decisions

- **Separation of Concerns**: Each layer has a single responsibility
- **Dependency Injection**: Layers depend on abstractions, not concrete implementations
- **Error Handling**: Custom exceptions for different error types
- **Type Safety**: Complete type hints for all functions and classes
- **Testability**: Pure functions and injected dependencies make testing easy

## 📋 Features

- ✅ Add tasks with priorities (low, medium, high)
- ✅ List all tasks or filter by status
- ✅ Mark tasks as completed
- ✅ Delete tasks
- ✅ Persistent storage (JSON file)
- ✅ Full error handling
- ✅ Comprehensive test suite

## 🚀 Usage

### Add a task

```bash
python task_manager.py add "Write documentation" --priority high
```

### List all tasks

```bash
python task_manager.py list
```

### List only pending tasks

```bash
python task_manager.py list --status pending
```

### Complete a task

```bash
python task_manager.py complete 1
```

### Delete a task

```bash
python task_manager.py delete 1
```

## 🧪 Testing

Run the complete test suite:

```bash
pytest test_task_manager.py -v
```

Run with coverage:

```bash
pytest test_task_manager.py --cov=task_manager --cov-report=term-missing
```

## ✅ Code Quality Checks

Before committing, run these checks:

```bash
# Format code
ruff format .

# Check linting
ruff check .

# Type check
mypy task_manager.py --strict

# Run tests
pytest test_task_manager.py
```

## 📁 File Structure

```
06_mini_project/
├── README.md                  # This file
├── task_manager.py           # Main application
└── test_task_manager.py      # Test suite
```

## 🎓 Learning Path

### 1. Read the Code

Start with `task_manager.py` from top to bottom:

1. **Exceptions** (lines 30-50) - Custom error types
2. **Enums** (lines 55-70) - Priority and Status enums
3. **Data Model** (lines 75-125) - Task class with validation
4. **Storage Layer** (lines 130-180) - File I/O with JSON
5. **Business Logic** (lines 185-260) - TaskManager
6. **CLI Layer** (lines 265-380) - User interface

### 2. Run the Application

Try all commands to understand the user experience:

```bash
python task_manager.py add "Learn Python" --priority high
python task_manager.py add "Build a project"
python task_manager.py list
python task_manager.py complete 1
python task_manager.py list --status completed
```

### 3. Study the Tests

Read `test_task_manager.py` to see:

- pytest fixtures for setup
- Parametrized tests
- Exception testing
- CLI testing with capsys
- Integration tests

### 4. Experiment

Modify the code to add features:

- Add task descriptions
- Add due dates
- Add tags/categories
- Export to CSV
- Search tasks by keyword

## 💡 Key Concepts Demonstrated

### 1. Type Safety

```python
def add_task(self, title: str, priority: Priority = Priority.MEDIUM) -> Task:
    """Add a new task."""
    # Full type hints throughout
```

### 2. Error Handling

```python
class TaskNotFoundError(TaskError):
    """Raised when task ID doesn't exist."""
    pass

# Later:
raise TaskNotFoundError(f"Task {task_id} not found")
```

### 3. SOLID Principles

- **Single Responsibility**: Each class has one job
- **Open/Closed**: Extend behavior without modifying existing code
- **Liskov Substitution**: TaskStorage could be swapped with DatabaseStorage
- **Interface Segregation**: Small, focused interfaces
- **Dependency Inversion**: Depend on abstractions (TaskStorage), not implementations

### 4. Context Managers (Implicit)

```python
with self.storage_path.open("r", encoding="utf-8") as f:
    content = f.read()  # File automatically closed
```

### 5. Dataclasses

```python
@dataclass
class Task:
    """Task data model."""
    id: int
    title: str
    # ... auto-generates __init__, __repr__, etc.
```

## 🔍 Code Review Checklist

When reviewing this code, check:

- [ ] All functions have type hints
- [ ] All functions have docstrings
- [ ] Errors are handled gracefully
- [ ] Tests cover happy path and edge cases
- [ ] No hardcoded paths (uses Path.home())
- [ ] User-friendly error messages
- [ ] Follows PEP 8 style guide

## 🎉 Congratulations!

You've completed the Building Programs layer! This mini project demonstrates that you can:

✅ Structure a real application
✅ Write clean, maintainable code
✅ Handle errors properly
✅ Write comprehensive tests
✅ Build user-friendly CLIs

## 📚 Next Steps

After mastering this project:

1. **Enhance It**: Add the features suggested in "Experiment"
2. **Share It**: Put it on GitHub with a nice README
3. **Move On**: Continue to Layer 3: Architectures!

The Architectures layer will teach you:

- Building automation scripts
- Creating production APIs with FastAPI
- Docker containerization
- Database management with SQLAlchemy
- Background jobs with Celery
- CI/CD pipelines

Keep coding! 🐍
