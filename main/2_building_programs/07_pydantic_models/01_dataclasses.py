"""
Building Programs 07: Data Models (Part 1 - Dataclasses)
========================================================

Before we talk about validation, let's look at the standard library's 
way of creating "data-only" classes: the `dataclass`.

Concepts:
- Decorator `@dataclass`
- Automatic `__init__`, `__repr__`, and `__eq__`
- Type hints as documentation
- When to use: Internal data structures, simple DTOs (Data Transfer Objects)
"""

from dataclasses import dataclass, asdict
from typing import List, Optional

@dataclass
class UserProfile:
    """
    A simple data holder for a user. 
    Notice we don't need to write a long __init__ method!
    """
    id: int
    username: str
    email: str
    bio: Optional[str] = None
    tags: Optional[List[str]] = None

    def __post_init__(self):
        """This runs after the auto-generated __init__."""
        if self.tags is None:
            self.tags = []

if __name__ == "__main__":
    # 1. Creation is clean
    user = UserProfile(
        id=1, 
        username="python_dev", 
        email="dev@example.com"
    )
    
    print(f"Created User: {user}")
    
    # 2. Easy conversion to dictionary
    user_data = asdict(user)
    print(f"As Dictionary: {user_data}")
    
    # 3. Equality works out of the box
    user2 = UserProfile(1, "python_dev", "dev@example.com")
    print(f"Are they the same? {user == user2}")

    # LIMITATION: Dataclasses don't check if your data is VALID at runtime.
    # user_bad = UserProfile(id="not-an-int", username=123, email=None) 
    # ^ This would "work" but cause bugs later. That's why we need Pydantic.
