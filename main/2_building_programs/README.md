# Layer 2: Building Programs

**Bridge the gap from syntax to software engineering**

You know the Python language. Now learn to use it *professionally* — file operations, error handling, testing, code quality, and CLI development.

---

## 📚 Structure

| Module | Topic | Time | What You'll Build |
|--------|-------|------|-------------------|
| 01_file_io | File operations, pathlib, context managers | 1.5-2h | File processor |
| 02_error_handling | Exceptions, custom errors, validation | 1.5-2h | Robust validator |
| 03_testing_basics | pytest, fixtures, parametrize | 2-2.5h | Test suite |
| 04_code_quality | ruff, mypy, git workflows | 2-2.5h | Quality pipeline |
| 05_cli_tools | argparse/typer, script organization | 1.5-2h | CLI application |
| 06_mini_project | Integrated CLI with all techniques | 2-3h | Task Manager CLI |
| 07_pydantic_models | Data validation and configuration | 1-2h | Type-safe models |

**Total Time**: ~11-16 hours


---

## 🎯 Learning Outcomes

After completing Building Programs, you will be able to:

✅ **Read and write files** using pathlib and context managers
✅ **Handle errors gracefully** with try/except and custom exceptions
✅ **Write tests** with pytest (fixtures, parametrize, mocking)
✅ **Lint code** with ruff to maintain quality
✅ **Type-check** with mypy in strict mode
✅ **Use git** effectively with trunk-based development
✅ **Build CLI tools** with argparse or typer
✅ **Integrate all skills** in a complete, tested, production-quality project

---

## 🚀 Prerequisites

### Required Knowledge
Before starting Building Programs, you must complete **Foundation Layer**:
- ✅ Foundation Core (all 5 modules)
- ✅ Foundation Advanced (all 5 modules)

### Why Prerequisites Matter
Building Programs applies Foundation concepts:
- File I/O uses data structures and context managers
- Error handling uses classes (custom exceptions)
- Testing requires functions, classes, and type hints
- Git workflow requires understanding code organization
- CLI tools use functions, classes, and argument parsing

---

## 🧩 Module Breakdown

### 01 — File I/O
**Learn**: pathlib, reading/writing files, context managers (`with`), CSV/JSON handling

**Build**: File processor that reads data, transforms it, and writes results

**Key Skills**:
- Use pathlib instead of os.path (modern, cross-platform)
- Understand `with` statements for resource management
- Read/write text, CSV, JSON files
- Handle file encodings properly

---

### 02 — Error Handling
**Learn**: try/except/else/finally, exception hierarchy, custom exceptions, validation patterns

**Build**: Data validator with meaningful error messages

**Key Skills**:
- Catch specific exceptions (not bare `except`)
- Create custom exception classes
- Use else and finally clauses
- Validate user input gracefully
- Log errors for debugging

---

### 03 — Testing Basics
**Learn**: pytest fundamentals, assertions, fixtures, parametrized tests, test organization

**Build**: Comprehensive test suite for previous modules

**Key Skills**:
- Write test functions and classes
- Use fixtures for setup/teardown
- Parametrize tests to reduce duplication
- Assert with clear failure messages
- Organize tests mirroring code structure

---

### 04 — Code Quality
**Learn**: ruff linting, mypy type-checking, git basics, trunk-based development, commit conventions

**Build**: Automated quality pipeline for your code

**Key Skills**:
- Configure and run ruff for linting
- Enable mypy strict mode and fix type errors
- Use git add, commit, push effectively
- Follow trunk-based development workflow
- Write conventional commit messages
- Integrate quality checks in development

---

### 05 — CLI Tools
**Learn**: argparse or typer, subcommands, argument parsing, script entry points

**Build**: CLI application with commands and options

**Key Skills**:
- Parse command-line arguments
- Create subcommands (e.g., `app create`, `app list`)
- Handle flags and options
- Provide help text and defaults
- Make scripts executable

---

### 06 — Mini Project
**Build**: Task Manager CLI — A complete application integrating everything

**Features**:
- File-based persistence (JSON storage)
- Error handling with custom exceptions
- Full pytest test coverage
- Linted with ruff (zero violations)
- Type-checked with mypy --strict
- Version controlled with git
- CLI interface with multiple commands

**This is your proof you can build professional Python programs!**

---

## 🚀 How to Use This Section

### Recommended Approach

1. **Work sequentially** — each module builds on the previous

2. **Complete all exercises** — they prepare you for the mini project

3. **Set up your environment properly**:
   ```bash
   cd main/2_building_programs
   # Install dependencies if needed
   uv sync
   ```

4. **Run code, tests, and quality checks** for every module:
   ```bash
   # Run module
   python 01_file_io/examples.py

   # Run tests
   pytest 01_file_io/tests/

   # Check quality
   ruff check 01_file_io/
   mypy 01_file_io/
   ```

5. **Apply to previous code** — go back and add tests to Foundation exercises

---

## 💡 Learning Strategies

### Test-Driven Learning

Starting with Module 03, write tests FIRST:
1. Read the requirements
2. Write a failing test
3. Implement the code
4. Run the test (should pass)
5. Refactor

### Code Review Yourself

Before moving to the next module:
1. Does my code pass `ruff check .`?
2. Does my code pass `mypy . --strict`?
3. Are all tests passing?
4. Have I committed my work with a clear message?

### Real-World Simulation

Treat the mini project like a real job assignment:
- Read requirements carefully
- Plan before coding
- Write tests
- Commit frequently
- Review your own PRs

---

## 🎓 Completion Checklist

- [ ] **01_file_io**
  - [ ] Can use pathlib effectively
  - [ ] Understand context managers
  - [ ] Read/write CSV and JSON
  - [ ] Completed exercises and tests

- [ ] **02_error_handling**
  - [ ] Can create custom exceptions
  - [ ] Use try/except properly
  - [ ] Validate input gracefully
  - [ ] Completed exercises and tests

- [ ] **03_testing_basics**
  - [ ] Can write pytest tests
  - [ ] Use fixtures and parametrize
  - [ ] Test previous modules
  - [ ] Completed exercises

- [ ] **04_code_quality**
  - [ ] Configured ruff and mypy
  - [ ] Code passes both tools
  - [ ] Understand git workflow
  - [ ] Made commits with good messages

- [ ] **05_cli_tools**
  - [ ] Built a CLI with argparse/typer
  - [ ] Implemented subcommands
  - [ ] Provided help text
  - [ ] Completed exercises

- [ ] **06_mini_project**
  - [ ] Task Manager fully functional
  - [ ] All tests passing
  - [ ] Zero ruff violations
  - [ ] Zero mypy errors (strict mode)
  - [ ] Committed to git
  - [ ] Documented with README

---

## 🔍 Common Pitfalls & How to Avoid Them

### Pitfall 1: Not Using Context Managers
```python
# DON'T:
file = open("data.txt")
data = file.read()
file.close()  # What if an exception occurs before this?

# DO:
with open("data.txt") as file:
    data = file.read()
# File automatically closed
```

### Pitfall 2: Bare Except Clauses
```python
# DON'T:
try:
    risky_operation()
except:  # Catches EVERYTHING, even KeyboardInterrupt!
    pass

# DO:
try:
    risky_operation()
except ValueError as e:  # Catch specific exceptions
    logger.error(f"Invalid value: {e}")
    raise
```

### Pitfall 3: Not Testing Edge Cases
```python
# Don't just test happy paths!
def test_divide():
    assert divide(10, 2) == 5  # Happy path

    # Also test edge cases:
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)  # Division by zero

    assert divide(0, 10) == 0  # Zero numerator
    assert divide(-10, 2) == -5  # Negative numbers
```

---

## 📖 Key Terminology

| Term | Definition |
|------|------------|
| **pathlib** | Modern, object-oriented path manipulation (better than os.path) |
| **Context Manager** | Object managing resources with `with` statements |
| **Exception** | Error that can be caught and handled |
| **Fixture** | pytest setup function providing test data |
| **Parametrize** | Running same test with different inputs |
| **Linting** | Static analysis to find code quality issues |
| **Type Checking** | Verifying type hints without running code |
| **Trunk-based Development** | Git workflow with short-lived branches |
| **CLI** | Command-Line Interface (terminal-based program) |

---

## 🛠️ Tools You'll Master

### ruff (Linter)
```bash
# Check code quality
ruff check .

# Auto-fix issues
ruff check . --fix

# Format code
ruff format .
```

### mypy (Type Checker)
```bash
# Basic type checking
mypy .

# Strict mode (recommended!)
mypy . --strict
```

### pytest (Testing Framework)
```bash
# Run all tests
pytest

# Run specific file
pytest tests/test_file_io.py

# Show coverage
pytest --cov=src tests/
```

### git (Version Control)
```bash
# Stage changes
git add .

# Commit with message
git commit -m "feat: add file processor"

# Push to remote
git push origin main
```

---

## 🔗 What's Next?

After completing Building Programs, you're ready for **Layer 3: Architectures**!

You can now write professional Python code. Next, learn to build production systems:
- **Automations**: File management, ETL, system tasks
- **Production API**: Docker, FastAPI, databases, CI/CD, Celery

**Next**: `../3_architectures/README.md`

---

## 📝 Tips for Success

1. **Write tests from day one** — it's a professional requirement
2. **Commit early, commit often** — git is your safety net
3. **Use linters before committing** — catch issues early
4. **Read error messages carefully** — they tell you exactly what's wrong
5. **Refactor ruthlessly** — make your code cleaner after it works
6. **Document your code** — future you will thank you

---

**Ready to build professional Python programs?**

```bash
cd 01_file_io
cat README.md
python examples.py
pytest tests/
```

🐍 **Let's write production-quality code!**
