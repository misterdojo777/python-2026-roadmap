"""
Type Hints & Static Analysis - Foundation Lesson 2
===================================================

Master Python's type annotation system and static type checking.

🎯 Learning Objectives:
  ✓ Understand type hint syntax and benefits
  ✓ Master Union, Optional, and generic types
  ✓ Use type hints with collections (List, Dict, etc.)
  ✓ Implement type aliases for complex types
  ✓ Use mypy for static type checking
  ✓ Connect type hints to Pydantic validation

⏱️ Time: 25 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lesson 1 (Basic Types)
"""

from typing import Optional, Any
from dataclasses import dataclass


# ============================================================================
# CHECKPOINT 1: Type Hint Syntax Refresher
# ============================================================================
"""
Type hints use the colon syntax:
  variable_name: type = value

They work with:
  - Basic types: int, str, float, bool
  - Collections: list, dict, set, tuple
  - Union types: Union[int, str] or int | str (Python 3.10+)
  - Optional: Optional[str] or str | None

Type hints are NOT enforced at runtime — they're promises to tools.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Basic type hints
age: int = 30
name: str = "Alice"
score: float = 95.5
passed: bool = True
no_value: None = None

print(f"age={age}, name={name}, score={score}, passed={passed}")


# ============================================================================
# CHECKPOINT 2: Union & Optional Types
# ============================================================================
"""
Real-world Python often has values that could be different types:

Union[int, str]  → Could be int OR str
Optional[str]    → Could be str OR None (same as str | None)

These are crucial for Pydantic models and API validation.

Modern Python (3.10+) uses the | operator:
  int | str instead of Union[int, str]
  str | None instead of Optional[str]
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Union: value can be one of several types
def parse_count(value: int | str) -> int:
    """Accept int or str, return int."""
    if isinstance(value, str):
        return int(value)
    return value

result1 = parse_count(42)      # Passes int
result2 = parse_count("100")   # Passes str
print(f"Parsed: {result1}, {result2}")

# Optional: value can be the type or None
def greet(name: Optional[str]) -> str:
    """Greet a user. Name is optional."""
    if name is None:
        return "Hello, stranger!"
    return f"Hello, {name}!"

print(greet("Alice"))
print(greet(None))


# ============================================================================
# CHECKPOINT 3: Generic Types with Collections
# ============================================================================
"""
Collections (list, dict, set, tuple) can hold different types.
Tell Python what type goes INSIDE them:

list[int]           → List of integers
dict[str, float]    → Dictionary with string keys and float values
set[str]            → Set of strings
tuple[int, str]     → Tuple of (int, str)

This is critical for Pydantic models and FastAPI request validation.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Generic collections (modern Python 3.9+)
numbers: list[int] = [1, 2, 3, 4, 5]
prices: dict[str, float] = {"apple": 1.5, "banana": 0.8}
tags: set[str] = {"python", "fastapi", "pydantic"}
coordinates: tuple[float, float] = (40.7128, -74.0060)

print(f"Numbers: {numbers}")
print(f"Prices: {prices}")
print(f"Tags: {tags}")
print(f"Coordinates: {coordinates}")

# Mix and match
data: dict[str, list[int]] = {
    "scores": [95, 87, 92],
    "counts": [10, 20, 30],
}
print(f"Nested: {data}")


# ============================================================================
# CHECKPOINT 4: Functions with Type Hints
# ============================================================================
"""
Function type hints specify:
  - Parameter types
  - Return type

Signature: def func(param: Type) -> ReturnType:

Benefits:
  ✓ IDE autocomplete (Pylance knows what methods you can call)
  ✓ mypy catches type mismatches BEFORE running
  ✓ FastAPI uses return type to generate API docs
  ✓ Pydantic uses it for response validation
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def calculate_total(price: float, quantity: int) -> float:
    """Calculate total cost."""
    return price * quantity

def safe_divide(a: float, b: float) -> float | None:
    """Divide a by b, return None if b is 0."""
    if b == 0:
        return None
    return a / b

def summarize_users(names: list[str]) -> str:
    """Create a summary string from a list of names."""
    if not names:
        return "No users"
    return f"Users: {', '.join(names)}"

print(f"Total: ${calculate_total(19.99, 3):.2f}")
print(f"Division: {safe_divide(10, 2)}")
print(f"Summary: {summarize_users(['Alice', 'Bob', 'Charlie'])}")


# ============================================================================
# CHECKPOINT 5: Type Aliases for Complex Types
# ============================================================================
"""
Reusable type definitions for complex types:

Instead of:  dict[str, list[int]]
Use:         ScoreData = dict[str, list[int]]

Then:        def process(data: ScoreData) -> None:

Benefits:
  ✓ Reduces clutter
  ✓ Makes intent clear (ScoreData is more readable than dict[str, list[int]])
  ✓ Easier to refactor (change type in one place)
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Define type aliases
UserId = int
UserName = str
UserData = dict[str, Any]
ScoreList = list[float]

def get_user(user_id: UserId) -> UserName:
    """Get username by ID."""
    return f"User_{user_id}"

def store_scores(user: UserName, scores: ScoreList) -> UserData:
    """Store user scores in a dict."""
    return {
        "user": user,
        "scores": scores,
        "average": sum(scores) / len(scores) if scores else 0,
    }

user = get_user(123)
data = store_scores(user, [95.0, 87.5, 92.0])
print(f"Stored: {data}")


# ============================================================================
# CHECKPOINT 6: Dataclasses with Type Hints
# ============================================================================
"""
Dataclasses are classes with automatic __init__, __repr__, etc.
All fields must have type hints.

They're perfect for:
  ✓ Data containers (no business logic)
  ✓ Pydantic models (which extend dataclasses)
  ✓ Type-safe data structures

Structure:
  @dataclass
  class ClassName:
      field1: Type1
      field2: Type2 = default_value
"""

# 🎮 TRY IT: Select and run with Shift+Enter

@dataclass
class User:
    """A user in our system."""
    id: int
    name: str
    email: str
    age: int | None = None
    is_active: bool = True

@dataclass
class Product:
    """A product in our catalog."""
    name: str
    price: float
    stock: int = 0
    tags: list[str] | None = None

# Create instances (automatic __init__)
user = User(id=1, name="Alice", email="alice@example.com", age=30)
product = Product(name="Laptop", price=999.99, stock=10, tags=["electronics", "computers"])

print(f"User: {user}")
print(f"Product: {product}")


# ============================================================================
# CHECKPOINT 7: Static Type Checking with mypy
# ============================================================================
"""
mypy is a tool that checks your type hints BEFORE running code.

It catches errors like:
  x: int = 5
  y: str = x + 1  ← mypy catches this! int can't add to str

Command: mypy your_file.py

Benefits:
  ✓ Catch bugs before runtime
  ✓ Refactor with confidence
  ✓ Document code intent
  ✓ IDE integration (Pylance, Pyright)

Note: We won't run mypy here, but it's essential in production.
"""

print("\n✅ Type Hints in Production:")
print("  mypy: static type checker (catches errors before runtime)")
print("  Pylance/Pyright: IDE type checkers (VS Code, PyCharm)")
print("  Pydantic: runtime validation using type hints")


# ============================================================================
# CHECKPOINT 8: Pydantic Connection (Preview)
# ============================================================================
"""
Pydantic is a data validation library that uses type hints.

Example:
  from pydantic import BaseModel
  
  class UserRequest(BaseModel):
      name: str
      age: int
      email: str | None = None
  
  # Pydantic validates against type hints:
  user = UserRequest(name="Alice", age=30)
  
  # Type errors are caught:
  user = UserRequest(name="Bob", age="not-a-number")
  ↑ Raises ValidationError!

FastAPI uses Pydantic models for request validation and response generation.

Your type hints are not just code comments — they're a contract.
"""

print("\n🔗 Pydantic Integration:")
print("  - Type hints define what data is valid")
print("  - Pydantic enforces these hints at runtime")
print("  - FastAPI generates API docs from these type hints")
print("  - You write less code, get more safety")


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
✓ Type hints: variable: Type = value
✓ Union: int | str (value can be one of several types)
✓ Optional: str | None (value can be type or None)
✓ Collections: list[int], dict[str, float], set[str]
✓ Functions: def func(param: Type) -> ReturnType:
✓ Type aliases: UserId = int (reduces clutter)
✓ Dataclasses: automatic __init__ with type hints
✓ mypy: static type checking (run mypy file.py)
✓ Pydantic: uses type hints for runtime validation
✓ FastAPI: generates API docs from type hints

Next lesson: Data structures in depth (lists, dicts, sets, tuples)
"""


if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 02_type_hints.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📋 Basic Type Hints:")
    age: int = 30
    name: str = "Alice"
    score: float = 95.5
    active: bool = True
    print(f"  age={age}, name={name}, score={score}, active={active}")
    
    print("\n🔀 Union & Optional Types:")
    def process_value(val: int | str) -> str:
        return f"Got: {val} (type: {type(val).__name__})"
    
    print(f"  {process_value(42)}")
    print(f"  {process_value('hello')}")
    
    print("\n📦 Generic Collections:")
    numbers: list[int] = [1, 2, 3, 4, 5]
    prices: dict[str, float] = {"apple": 1.5, "banana": 0.8}
    print(f"  numbers={numbers}")
    print(f"  prices={prices}")
    
    print("\n⚙️ Functions with Type Hints:")
    def add(a: int, b: int) -> int:
        return a + b
    
    result = add(5, 3)
    print(f"  add(5, 3) = {result}")
    
    print("\n✨ Dataclass Example:")
    @dataclass
    class Person:
        name: str
        age: int
        email: str | None = None
    
    person = Person(name="Bob", age=25, email="bob@example.com")
    print(f"  {person}")
    
    print("\n💡 Why Type Hints Matter:")
    print("  ✓ Pydantic uses them for validation")
    print("  ✓ FastAPI generates API docs from them")
    print("  ✓ mypy catches errors before runtime")
    print("  ✓ IDE provides better autocomplete")
