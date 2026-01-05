"""
Args & Kwargs - Foundation Lesson 5b
=====================================

Master flexible parameters with *args and **kwargs.

🎯 Learning Objectives:
  ✓ Understand *args for variable positional arguments
  ✓ Understand **kwargs for variable keyword arguments
  ✓ Combine args, kwargs, and regular parameters
  ✓ Unpack collections with * and **
  ✓ Know when to use args/kwargs
  ✓ Handle args/kwargs with type hints
  ✓ Apply in production patterns (FastAPI, decorators)

⏱️ Time: 20 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-5 (Variables, Types, Data Structures, Control Flow, Functions)
"""

# ============================================================================
# CHECKPOINT 1: *args — Variable Positional Arguments
# ============================================================================
"""
*ARGS: Accept ANY number of positional arguments as a tuple.

Syntax: def func(*args):
        # args is a tuple of all positional args

Perfect for:
  - Functions that accept variable number of items
  - sum(), print(), etc.
  - Forwarding arguments to other functions
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Function accepting variable args
def add_all(*args: int) -> int:
    """Sum all provided numbers."""
    total = 0
    for num in args:
        total += num
    return total

print(f"add_all(1) = {add_all(1)}")
print(f"add_all(1, 2, 3) = {add_all(1, 2, 3)}")
print(f"add_all(1, 2, 3, 4, 5) = {add_all(1, 2, 3, 4, 5)}")

# What args actually is
def show_args(*args):
    """Show what args contains."""
    print(f"args type: {type(args)}")
    print(f"args value: {args}")
    print(f"args length: {len(args)}")

show_args("hello", "world", 42)

# Practical: String formatting
def format_message(prefix: str, *parts: str) -> str:
    """Format message with prefix and variable parts."""
    body = " ".join(parts)
    return f"{prefix}: {body}"

print(f"\n{format_message('INFO', 'Process', 'started')}")
print(f"{format_message('ERROR', 'Database', 'connection', 'failed')}")


# ============================================================================
# CHECKPOINT 2: **kwargs — Variable Keyword Arguments
# ============================================================================
"""
**KWARGS: Accept ANY keyword arguments as a dict.

Syntax: def func(**kwargs):
        # kwargs is a dict of all keyword args

Perfect for:
  - Configuration options
  - Flexible object initialization
  - Forwarding keyword arguments
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Function accepting variable kwargs
def create_config(**kwargs: str | int | bool) -> dict:
    """Create config from keyword arguments."""
    return kwargs

config = create_config(
    host="localhost",
    port=8000,
    debug=True,
    workers=4,
)
print(f"Config: {config}")

# What kwargs actually is
def show_kwargs(**kwargs):
    """Show what kwargs contains."""
    print(f"kwargs type: {type(kwargs)}")
    print(f"kwargs value: {kwargs}")
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print("\nshow_kwargs output:")
show_kwargs(name="Alice", age=30, city="NYC")

# Practical: Database query builder
def query_users(limit: int = 10, **filters) -> dict:
    """Build user query with filters."""
    query = {"limit": limit, "filters": filters}
    return query

result = query_users(limit=5, status="active", country="USA")
print(f"\nQuery: {result}")


# ============================================================================
# CHECKPOINT 3: Combining args, kwargs, and Regular Parameters
# ============================================================================
"""
ORDER MATTERS: regular → *args → **kwargs

  def func(required, optional=default, *args, **kwargs):
      # required: regular positional
      # optional: with default
      # *args: extra positional
      # **kwargs: extra keyword
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def flexible_function(
    required: str,
    optional: str = "default",
    *args: str,
    **kwargs: str | int,
) -> dict:
    """Function with all parameter types."""
    return {
        "required": required,
        "optional": optional,
        "args": args,
        "kwargs": kwargs,
    }

result = flexible_function(
    "hello",
    "world",
    "extra1",
    "extra2",
    name="Alice",
    age=30,
)

print(f"Result: {result}")

# Practical: Logger function
def log_message(
    level: str,
    message: str,
    *details,
    timestamp: bool = True,
    **metadata,
) -> str:
    """Log message with flexible details and metadata."""
    log_entry = f"[{level}] {message}"
    
    if details:
        log_entry += f" | Details: {', '.join(details)}"
    
    if timestamp:
        log_entry += " | TS: 2025-12-12"
    
    if metadata:
        meta_str = ", ".join(f"{k}={v}" for k, v in metadata.items())
        log_entry += f" | {meta_str}"
    
    return log_entry

print(f"\n{log_message('INFO', 'User logged in', 'successful auth', user_id=123)}")
print(f"{log_message('ERROR', 'Connection failed', 'timeout', 'retry 1', severity=5)}")


# ============================================================================
# CHECKPOINT 4: Unpacking with * and **
# ============================================================================
"""
UNPACKING: Expand collections into arguments.

  *list  → Unpack list as positional args
  **dict → Unpack dict as keyword args

Opposite of *args and **kwargs!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Unpacking list with *
def add(a: int, b: int, c: int) -> int:
    return a + b + c

numbers = [1, 2, 3]
result = add(*numbers)  # Unpacks [1, 2, 3] → add(1, 2, 3)
print(f"add(*[1, 2, 3]) = {result}")

# Unpacking dict with **
def greet(greeting: str, name: str, punctuation: str) -> str:
    return f"{greeting}, {name}{punctuation}"

params = {"greeting": "Hello", "name": "Alice", "punctuation": "!"}
result = greet(**params)  # Unpacks dict → greet(greeting=..., name=..., punctuation=...)
print(f"greet(**params) = {result}")

# Practical: Merging dicts
config1 = {"host": "localhost", "port": 8000}
config2 = {"debug": True, "workers": 4}
config3 = {"timeout": 30}

merged = {**config1, **config2, **config3}
print(f"\nMerged config: {merged}")

# Unpacking in function calls
def process_data(*args, **kwargs):
    print(f"Positional: {args}")
    print(f"Keyword: {kwargs}")

data = [1, 2, 3]
opts = {"name": "test", "verbose": True}
process_data(*data, **opts)


# ============================================================================
# CHECKPOINT 5: Type Hints with args & kwargs
# ============================================================================
"""
TYPE HINTS for flexible parameters:

  *args: type    → Each arg is that type
  **kwargs: type → Each value is that type

Examples:
  def func(*args: int) -> int  → All args are integers
  def func(**kwargs: str) -> dict → All values are strings
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def sum_numbers(*args: int) -> int:
    """Sum integer arguments."""
    return sum(args)

print(f"sum_numbers(1, 2, 3, 4, 5) = {sum_numbers(1, 2, 3, 4, 5)}")

def format_config(name: str, **options: str | int | bool) -> str:
    """Format config with name and options."""
    opts_str = ", ".join(f"{k}={v}" for k, v in options.items())
    return f"{name}: {opts_str}"

print(f"{format_config('db', host='localhost', port=5432, ssl=True)}")

# Practical: Request handler
from typing import Any

def handle_request(endpoint: str, method: str, **headers: Any) -> dict:
    """Handle HTTP request with flexible headers."""
    return {
        "endpoint": endpoint,
        "method": method,
        "headers": headers,
    }

request = handle_request(
    "/api/users",
    "GET",
    Authorization="Bearer token123",
    ContentType="application/json",
)
print(f"\nRequest: {request}")


# ============================================================================
# CHECKPOINT 6: When to Use args & kwargs
# ============================================================================
"""
USE *args WHEN:
  ✓ Unknown number of similar items
  ✓ sum(), print(), format()
  ✗ Too many makes signature confusing

USE **kwargs WHEN:
  ✓ Optional configuration/options
  ✓ Flexible keyword arguments
  ✓ Forwarding to other functions
  ✗ Required parameters (use named args instead)

AVOID OVERUSING:
  ✓ If function signature is unclear, use explicit parameters
  ✓ Document what *args and **kwargs are used for
  ✓ Use type hints to clarify
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# ❌ CONFUSING: What does this function do?
def process(*args, **kwargs):  # Unclear!
    pass

# ✓ CLEAR: Explicit parameters
def process_users(
    users: list[dict],
    *,  # Force keyword-only after this
    include_active: bool = True,
    include_inactive: bool = False,
) -> list[dict]:
    """Filter users based on status."""
    result = []
    for user in users:
        if user.get("active") and include_active:
            result.append(user)
        elif not user.get("active") and include_inactive:
            result.append(user)
    return result

users = [
    {"name": "Alice", "active": True},
    {"name": "Bob", "active": False},
]

active = process_users(users)
print(f"Active users: {active}")

all_users = process_users(users, include_inactive=True)
print(f"All users: {all_users}")


# ============================================================================
# CHECKPOINT 7: Production Context — Decorators & FastAPI
# ============================================================================
"""
*args and **kwargs are crucial for:

1. DECORATORS (covered in advanced lessons):
  def decorator(func):
      def wrapper(*args, **kwargs):
          # Do something before
          result = func(*args, **kwargs)
          # Do something after
          return result
      return wrapper

2. FASTAPI REQUEST HANDLING:
  @app.post("/users")
  async def create_user(
      user: CreateUserRequest,
      **extra_params: Any,  # Capture extra query params
  ) -> UserResponse:
      ...

3. PLUGIN SYSTEMS (Registry pattern):
  def register_handler(**config):
      # Register with flexible config
      ...

4. DATABASE BUILDERS:
  db.query(User).filter(**filters).all()
  # filters is dict of {column: value} pairs

5. TEST PARAMETRIZATION:
  def test_function(*test_cases, **expected):
      ...
"""

print("\n🚀 args & kwargs in Production:")
print("  - Decorators: forward all args/kwargs")
print("  - FastAPI: capture extra parameters")
print("  - Plugins: flexible configuration")
print("  - Builders: dynamic filters")
print("  - Tests: parametrized test cases")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Create function: def print_items(*args)
   - Print each item on new line
   - Test with different numbers of arguments

2. Create function: def create_dict(**kwargs)
   - Return dict from keyword arguments
   - Add validation: at least one kwarg required

3. Create unpacking example:
   - List with data
   - Dict with options
   - Unpack both into function call

Example:
  print_items("a", "b", "c")  →  a\nb\nc
  create_dict(name="Alice", age=30)  →  {"name": "Alice", "age": 30}
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
*ARGS:
  ✓ Accept variable number of positional arguments
  ✓ Becomes a tuple: (*args) → args
  ✓ Type hint: *args: type
  ✓ Use: sum(), print(), flexible lists

**KWARGS:
  ✓ Accept variable number of keyword arguments
  ✓ Becomes a dict: (**kwargs) → kwargs
  ✓ Type hint: **kwargs: type
  ✓ Use: configuration, options, flexible dicts

UNPACKING:
  ✓ *list expands list to positional args
  ✓ **dict expands dict to keyword args
  ✓ Opposite of *args and **kwargs

ORDER:
  ✓ regular → default → *args → keyword-only → **kwargs

BEST PRACTICES:
  ✓ Use type hints to clarify
  ✓ Document what *args/**kwargs contain
  ✓ Avoid overuse (prefer explicit parameters)
  ✓ Use * to force keyword-only arguments
  ✓ Useful for decorators and flexible APIs

Next lesson: Scope and closures
"""


# ============================================================================
# This block only runs when you execute: python 02_args_kwargs.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 02_args_kwargs.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 *args Example:")
    def add_all(*args: int) -> int:
        return sum(args)
    print(f"add_all(1, 2, 3, 4, 5) = {add_all(1, 2, 3, 4, 5)}")
    
    print("\n🔑 **kwargs Example:")
    def create_config(**kwargs) -> dict:
        return kwargs
    cfg = create_config(host="localhost", port=8000, debug=True)
    print(f"Config: {cfg}")
    
    print("\n⚡ Unpacking Examples:")
    numbers = [10, 20, 30]
    print(f"add_all(*[10, 20, 30]) = {add_all(*numbers)}")
    
    config = {"host": "localhost", "port": 8000}
    params = {"timeout": 30}
    merged = {**config, **params}
    print(f"Merged: {merged}")
    
    print("\n✅ Args & Kwargs Complete!")
