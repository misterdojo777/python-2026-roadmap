"""Building Programs - Module 04: Code Quality
============================================

Learn code quality tools and workflows:
- ruff for linting and formatting
- mypy for type checking
- git basics and workflows
- Trunk-based development

Prerequisites: Foundation Layer + Modules 01-03
Time: 2-2.5 hours
"""

# ============================================================================
# SECTION 1: RUFF - LINTING AND FORMATTING
# ============================================================================

print("=" * 70)
print("RUFF - Modern Python Linter and Formatter")
print("=" * 70)

print("""
Ruff is a fast Python linter and formatter.

Commands:
    ruff check .              # Check for issues
    ruff check . --fix        # Auto-fix issues
    ruff format .             # Format code

Common issues ruff catches:
    - Unused imports
    - Unused variables
    - Line too long
    - Missing docstrings
    - Naming conventions
    - And much more!

Example good code:
""")


def calculate_total(items: list[float]) -> float:
    """Calculate total of items."""
    return sum(items)


# ============================================================================
# SECTION 2: MYPY - TYPE CHECKING
# ============================================================================

print("\n" + "=" * 70)
print("MYPY - Static Type Checker")
print("=" * 70)

print("""
mypy checks type hints without running code.

Commands:
    mypy .                    # Basic type check
    mypy . --strict           # Strict mode (recommended!)

Type-safe example:
""")


def greet(name: str) -> str:
    """Greet a person (type-safe)."""
    return f"Hello, {name}!"


# This would fail mypy:
# result: int = greet("Alice")  # Type error: expected int, got str

# ============================================================================
# SECTION 3: GIT BASICS
# ============================================================================

print("\n" + "=" * 70)
print("GIT - Version Control")
print("=" * 70)

print("""
Essential git commands:

Setup:
    git config --global user.name "Your Name"
    git config --global user.email "you@example.com"

Daily workflow:
    git status                # Check status
    git add .                 # Stage all changes
    git add file.py           # Stage specific file
    git commit -m "message"   # Commit changes
    git push                  # Push to remote
    git pull                  # Pull from remote

Branching:
    git branch feature-x      # Create branch
    git checkout feature-x    # Switch to branch
    git checkout -b feature-x # Create and switch

Trunk-based development:
    - Work on short-lived branches
    - Merge to main frequently
    - Keep main always deployable
    - Use feature flags for incomplete work

Commit message format:
    type: subject

    Types: feat, fix, docs, refactor, test, chore

    Examples:
        feat: add user authentication
        fix: resolve login bug
        docs: update README
""")

# ============================================================================
# SECTION 4: QUALITY WORKFLOW
# ============================================================================

print("\n" + "=" * 70)
print("QUALITY WORKFLOW")
print("=" * 70)

print("""
Before committing code:

1. Run tests:
    pytest

2. Check linting:
    ruff check .

3. Check types:
    mypy . --strict

4. Format code:
    ruff format .

5. Commit:
    git add .
    git commit -m "feat: add new feature"

6. Push:
    git push

Automation tip:
    Create a pre-commit hook to run these checks automatically!
""")

# ============================================================================
# SUMMARY
# ============================================================================

print("\n" + "=" * 70)
print("MODULE SUMMARY")
print("=" * 70)
print("""
✅ What you learned:
   1. ruff for linting and formatting
   2. mypy for static type checking
   3. git for version control
   4. Trunk-based development workflow
   5. Quality check automation

📚 Next: 05_cli_tools/ - Build CLI apps!

💡 Pro tips:
   - Run quality checks before every commit
   - Use mypy --strict from day one
   - Write meaningful commit messages
   - Commit early, commit often
   - Keep branches short-lived
""")


def main() -> None:
    """Main function."""
    print("\n🐍 Building Programs 04: Code Quality")
    print("=" * 70)


if __name__ == "__main__":
    main()
