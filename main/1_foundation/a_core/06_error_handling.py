"""
Error Handling & Exceptions - Foundation Lesson
===============================================

Learn how to handle errors safely and write robust code.

🎯 Learning Objectives:
  ✓ Understand exceptions and when to raise them
  ✓ Use try/except/else/finally correctly
  ✓ Create and use custom exceptions
  ✓ Use context managers for resource safety
  ✓ Best practices for error propagation and logging

⏱️ Time: 30 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Basic functions and control flow
"""

# ============================================================================
# IMPORTANT RUNNING NOTE
# ============================================================================
"""
- Use Shift+Enter to run any focused code block interactively.
- Running the whole file (python ...) will execute only the demo block
  inside `if __name__ == "__main__":`.
"""

# ============================================================================
# CHECKPOINT 1: What is an Exception?
# ============================================================================
"""
Exceptions are Python's way to signal errors during execution.
They interrupt normal control flow and can be handled with try/except.

Think: "Something unexpected happened — either fix it, recover, or fail fast."
"""

# Example: ZeroDivisionError
numerator = 10
denominator = 0

# 🎮 TRY IT: Select and run the next 4 lines with Shift+Enter
try:
    result = numerator / denominator
    print("Result:", result)
except ZeroDivisionError as exc:
    print("Caught ZeroDivisionError:", exc)


# ============================================================================
# CHECKPOINT 2: try / except / else / finally
# ============================================================================
"""
- try: code that might raise
- except: handle specific errors
- else: runs if no exception
- finally: always runs (cleanup)
"""

# 🎮 TRY IT: Select and run this block with Shift+Enter
try:
    value = int("123")  # change to "abc" to raise ValueError
except ValueError as ve:
    print("Conversion failed:", ve)
else:
    print("Conversion succeeded:", value)
finally:
    print("This always runs (cleanup)")


# ============================================================================
# CHECKPOINT 3: Catching multiple exceptions
# ============================================================================
"""
You can catch multiple exceptions in one clause, or have multiple except blocks.
Prefer catching specific exceptions — avoid bare `except:`.
"""

# 🎮 TRY IT: Select and run with Shift+Enter
try:
    x = int("not-a-number")
    y = 10 / 0
except (ValueError, ZeroDivisionError) as exc:
    print("Handled either conversion or division error:", type(exc).__name__, exc)


# ============================================================================
# CHECKPOINT 4: Raising exceptions and custom exceptions
# ============================================================================
"""
Use `raise` to signal errors intentionally. Create custom exception types
for clearer error handling in large codebases.
"""

class ValidationError(Exception):
    """Raised when validation fails."""
    pass


def validate_age(age: int) -> None:
    """Validate that age is in an expected range.

    Raises:
        ValidationError: if age is out of range
    """
    if not (0 <= age <= 120):
        raise ValidationError(f"Invalid age: {age}")


# 🎮 TRY IT: Select and run with Shift+Enter
try:
    validate_age(150)
except ValidationError as e:
    print("Validation failed:", e)


# ============================================================================
# CHECKPOINT 5: When to raise vs return error values
# ============================================================================
"""
- Raise exceptions for truly exceptional or programmer-facing errors.
- For expected invalid user input, you can raise a ValueError or return
  a structured error (depends on API design).

Rule of thumb: Prefer raising exceptions in internal code so callers
can choose how to handle them (fail fast vs recover).
"""

# Example: function that returns None vs raising

def parse_int_or_none(s: str) -> int | None:
    try:
        return int(s)
    except ValueError:
        return None


def parse_int_or_raise(s: str) -> int:
    try:
        return int(s)
    except ValueError as exc:
        raise ValueError(f"Cannot parse int from {s!r}") from exc


# 🎮 TRY IT: Select and run with Shift+Enter
print(parse_int_or_none("10"))  # 10
print(parse_int_or_none("abc"))  # None

try:
    print(parse_int_or_raise("abc"))
except ValueError as err:
    print("Raised:", err)


# ============================================================================
# CHECKPOINT 6: Exception Chaining and `from`
# ============================================================================
"""
Use `raise NewError from exc` to chain exceptions — keeps original context
and helps debugging while presenting a higher-level error to the caller.
"""

# 🎮 TRY IT: Select and run with Shift+Enter
try:
    try:
        int("x")
    except ValueError as e:
        raise RuntimeError("Parsing failed") from e
except RuntimeError as r:
    print("Outer error:", r)
    print("Cause:", r.__cause__)


# ============================================================================
# CHECKPOINT 7: Context Managers for Safe Cleanup (with / __enter__/__exit__)
# ============================================================================
"""
Context managers ensure resources are cleaned up reliably (files, locks,
connections). Use `with` for automatic cleanup.
"""

# Simple context manager example
class DummyResource:
    def __enter__(self):
        print("Opening resource")
        return self

    def do_work(self):
        print("Working")

    def __exit__(self, exc_type, exc, tb):
        print("Closing resource")
        if exc_type:
            print("Exception inside with:", exc_type.__name__, exc)
        # Returning False re-raises exceptions; True swallows them
        return False


# 🎮 TRY IT: Select and run with Shift+Enter
with DummyResource() as r:
    r.do_work()
    # Uncomment to test exception handling inside context:
    # raise ValueError("Oops")


# ============================================================================
# CHECKPOINT 8: Best Practices & Logging
# ============================================================================
"""
- Avoid bare `except:` — catch specific exception types.
- Fail fast for programmer errors; handle user errors gracefully.
- Use custom exceptions to clarify error domains.
- Use context managers for resource handling.
- Log exceptions with stack traces when debugging production issues.

Next lesson will cover logging in depth; for now, use prints for demos.
"""


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Implement a simple file reader function `read_numbers(path)` that:
   - Reads lines from a text file
   - Converts each line to int
   - Skips empty lines
   - Raises a custom `FileFormatError` if any non-empty line cannot be parsed

2. Create a context manager `suppress_errors(exc_type)` that temporarily
   suppresses a given exception type inside a `with` block.

3. Test both interactively using Shift+Enter.
"""


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================
"""
✓ Use try/except/else/finally correctly
✓ Catch specific exceptions, not everything
✓ Raise custom exceptions for clarity
✓ Use `raise ... from exc` to chain errors
✓ Prefer context managers (with) for cleanup

Next lesson: Generators & `yield` (memory-efficient iteration)
"""


# Demo runner — only runs when file executed directly
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 06_error_handling.py - Demonstration")
    print("=" * 70)

    # Quick demonstrations
    try:
        validate_age(-5)
    except ValidationError as ve:
        print("Demo caught validation:", ve)

    with DummyResource() as res:
        res.do_work()

    # Demonstrate parse behavior
    print("parse_int_or_none('42') ->", parse_int_or_none("42"))
    try:
        parse_int_or_raise("notint")
    except ValueError as e:
        print("Demo raised:", e)
