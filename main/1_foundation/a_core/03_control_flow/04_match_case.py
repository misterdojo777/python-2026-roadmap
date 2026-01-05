"""
Match-Case Pattern Matching - Foundation Lesson 4d
===================================================

Master Python 3.10+ pattern matching for elegant control flow.

🎯 Learning Objectives:
  ✓ Understand match-case syntax
  ✓ Use literal patterns (exact values)
  ✓ Use multiple patterns (OR patterns)
  ✓ Use capture patterns (extract values)
  ✓ Use sequence and mapping patterns
  ✓ Use guard conditions (if clauses)
  ✓ Understand pattern matching use cases
  ✓ Know when to use match vs. if/elif

⏱️ Time: 20 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-4 (Variables, Types, Data Structures, Conditionals, Loops)
Note: Requires Python 3.10+
"""

# ============================================================================
# CHECKPOINT 1: Basic match-case — Replacing if/elif/else
# ============================================================================
"""
MATCH-CASE: Pattern matching for cleaner control flow.

Syntax:
  match value:
      case pattern1:
          # Action for pattern1
      case pattern2:
          # Action for pattern2
      case _:  # Default (like else)
          # Action if no match

Like a switch/case in other languages, but more powerful!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Function with match-case
def get_day_type(day: str) -> str:
    """Classify day of week."""
    match day:
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            return "weekday"
        case "Saturday" | "Sunday":
            return "weekend"
        case _:  # Default case (catch-all)
            return "invalid"

print(get_day_type("Monday"))    # "weekday"
print(get_day_type("Saturday"))  # "weekend"
print(get_day_type("Holiday"))   # "invalid"

# Numeric patterns
def http_status(code: int) -> str:
    """Get HTTP status description."""
    match code:
        case 200:
            return "OK"
        case 201:
            return "Created"
        case 400:
            return "Bad Request"
        case 404:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _:
            return "Unknown"

print(f"\n200: {http_status(200)}")
print(f"404: {http_status(404)}")
print(f"999: {http_status(999)}")


# ============================================================================
# CHECKPOINT 2: Multiple Patterns (OR Pattern)
# ============================================================================
"""
Use | (pipe) to match multiple patterns in one case:

  case pattern1 | pattern2 | pattern3:
      # Matches any of the patterns

This is cleaner than multiple if/elif checks!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def get_color_code(color: str) -> str:
    """Get hex code for color."""
    match color:
        case "red" | "crimson" | "scarlet":
            return "#FF0000"
        case "blue" | "navy" | "cobalt":
            return "#0000FF"
        case "green" | "lime" | "emerald":
            return "#00FF00"
        case "yellow" | "gold" | "amber":
            return "#FFFF00"
        case _:
            return "#000000"  # Black default

print(f"red: {get_color_code('red')}")
print(f"navy: {get_color_code('navy')}")
print(f"gold: {get_color_code('gold')}")
print(f"unknown: {get_color_code('purple')}")


# ============================================================================
# CHECKPOINT 3: Capture Patterns — Extract Values
# ============================================================================
"""
CAPTURE PATTERN: Extract value and bind to variable.

Syntax: case variable_name:
        # variable_name = the matched value

Useful for:
  - Extracting the actual value
  - Processing any value of a type
  - Building on captured values
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def format_response(response: int | str) -> str:
    """Format response, handling both int and str."""
    match response:
        case 200:
            return "Success"
        case code if isinstance(code, int):  # Capture and guard
            return f"HTTP Error: {code}"
        case message:  # Capture any remaining value
            return f"Response: {message}"

print(format_response(200))       # "Success"
print(format_response(404))       # "HTTP Error: 404"
print(format_response("OK"))      # "Response: OK"

# Extract from data structures
def process_command(cmd: tuple[str, ...]) -> str:
    """Process command tuple."""
    match cmd:
        case ["help"]:
            return "Show help"
        case ["status"]:
            return "Show status"
        case ["set", key, value]:  # Extract positional items
            return f"Set {key} = {value}"
        case ["echo", message]:
            return f"Echo: {message}"
        case _:
            return "Unknown command"

print(f"\n{process_command(('help',))}")
print(f"{process_command(('set', 'name', 'Alice'))}")
print(f"{process_command(('echo', 'hello'))}")


# ============================================================================
# CHECKPOINT 4: Sequence Patterns — Match Lists & Tuples
# ============================================================================
"""
SEQUENCE PATTERN: Match against list/tuple structure.

Syntax: case [pattern1, pattern2, ...]:
        case (pattern1, pattern2, ...):

Can use:
  - Literal values: ["hello", "world"]
  - Variable captures: [first, second]
  - Wildcards: [first, _, last]
  - Rest operator: [first, *rest, last]

Perfect for unpacking and validating structure!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def process_point(point: tuple[int | str, ...]) -> str:
    """Process point with pattern matching."""
    match point:
        case (0, 0):
            return "Origin"
        case (0, y):  # x is 0, capture y
            return f"On Y-axis at {y}"
        case (x, 0):  # y is 0, capture x
            return f"On X-axis at {x}"
        case (x, y):  # Capture both
            return f"Point ({x}, {y})"
        case _:
            return "Invalid point"

print(f"{process_point((0, 0))}")      # "Origin"
print(f"{process_point((0, 5))}")      # "On Y-axis at 5"
print(f"{process_point((3, 4))}")      # "Point (3, 4)"

# REST OPERATOR: Match remaining items
def process_list(items: list[int]) -> str:
    """Process list with varying length."""
    match items:
        case []:
            return "Empty list"
        case [single]:
            return f"Single item: {single}"
        case [first, second]:
            return f"Two items: {first}, {second}"
        case [first, *middle, last]:  # *middle captures remaining
            return f"First: {first}, Middle: {middle}, Last: {last}"
        case _:
            return "Unknown"

print(f"\n{process_list([])}")
print(f"{process_list([1])}")
print(f"{process_list([1, 2])}")
print(f"{process_list([1, 2, 3, 4, 5])}")


# ============================================================================
# CHECKPOINT 5: Mapping Patterns — Match Dicts
# ============================================================================
"""
MAPPING PATTERN: Match against dict structure.

Syntax: case {"key": pattern, ...}:

Can use:
  - Literal keys: {"name": name_var}
  - Capture values: {"name": name}
  - Nested patterns: {"user": {"id": id_var}}
  - Rest: {**rest} (capture remaining keys)

Perfect for processing API requests/responses!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def process_user(data: dict[str, str | int]) -> str:
    """Process user data with pattern matching."""
    match data:
        case {"name": name, "age": age, "email": email}:
            return f"{name}, {age} years old, {email}"
        case {"name": name, "age": age}:
            return f"{name}, {age} years old (no email)"
        case {"name": name}:
            return f"User: {name}"
        case {}:
            return "Empty user data"
        case _:
            return "Invalid format"

print(f"{process_user({'name': 'Alice', 'age': 30, 'email': 'alice@example.com'})}")
print(f"{process_user({'name': 'Bob', 'age': 25})}")
print(f"{process_user({'name': 'Charlie'})}")

# Nested patterns (API response)
def process_response(resp: dict[str, str | dict[str, str]]) -> str:
    """Process API response with nested structure."""
    match resp:
        case {"status": "success", "data": {"id": user_id, "name": name}}:
            return f"User {user_id}: {name}"
        case {"status": "error", "message": error}:
            return f"Error: {error}"
        case {"status": status}:
            return f"Status: {status}"
        case _:
            return "Unknown response format"

print(f"\n{process_response({'status': 'success', 'data': {'id': '123', 'name': 'Alice'}})}")
print(f"{process_response({'status': 'error', 'message': 'Not found'})}")


# ============================================================================
# CHECKPOINT 6: Guard Conditions (if Clause)
# ============================================================================
"""
GUARD: Add additional conditions with 'if'.

Syntax: case pattern if condition:
        # Only matches if pattern AND condition both true

Combines pattern matching with validation!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def grade_score(score: int) -> str:
    """Grade based on score with guards."""
    match score:
        case n if n >= 90:
            return "A"
        case n if n >= 80:
            return "B"
        case n if n >= 70:
            return "C"
        case n if n >= 60:
            return "D"
        case n if n >= 0:
            return "F"
        case _:
            return "Invalid score"

print(f"95: {grade_score(95)}")
print(f"85: {grade_score(85)}")
print(f"75: {grade_score(75)}")

# Combine pattern + guard
def validate_user(user: dict[str, str | int]) -> str:
    """Validate user with pattern + guard."""
    match user:
        case {"name": name, "age": age} if age >= 18:
            return f"{name} is adult"
        case {"name": name, "age": age} if age > 0:
            return f"{name} is minor"
        case {"name": name}:
            return f"{name} (age unknown)"
        case _:
            return "Invalid user"

print(f"\n{validate_user({'name': 'Alice', 'age': 30})}")
print(f"{validate_user({'name': 'Bob', 'age': 10})}")


# ============================================================================
# CHECKPOINT 7: Class Patterns — Match Custom Objects
# ============================================================================
"""
CLASS PATTERN: Match against object attributes.

Syntax: case ClassName(attr1=pattern1, attr2=pattern2):

Perfect for:
  - Processing dataclass instances
  - Handling typed objects
  - Production: Pydantic models
"""

# 🎮 TRY IT: Select and run with Shift+Enter

from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

@dataclass
class Rectangle:
    width: int
    height: int

def describe_shape(shape: object) -> str:
    """Describe shape using pattern matching."""
    match shape:
        case Point(x=0, y=0):
            return "Point at origin"
        case Point(x=0, y=y):
            return f"Point on Y-axis at {y}"
        case Point(x=x, y=0):
            return f"Point on X-axis at {x}"
        case Point(x=x, y=y):
            return f"Point ({x}, {y})"
        case Rectangle(width=w, height=h) if w == h:
            return f"Square {w}x{h}"
        case Rectangle(width=w, height=h):
            return f"Rectangle {w}x{h}"
        case _:
            return "Unknown shape"

print(f"{describe_shape(Point(0, 0))}")
print(f"{describe_shape(Point(5, 0))}")
print(f"{describe_shape(Point(3, 4))}")
print(f"{describe_shape(Rectangle(5, 5))}")
print(f"{describe_shape(Rectangle(4, 6))}")


# ============================================================================
# CHECKPOINT 8: Production Context — When to Use match-case
# ============================================================================
"""
When to use match-case vs. if/elif:

USE MATCH-CASE:
  ✓ Pattern matching (extracting structure)
  ✓ Processing different data types
  ✓ Complex validation with structure
  ✓ Cleaner than many if/elif branches
  ✓ Processing enum-like values

USE IF/ELIF:
  ✓ Simple numeric comparisons
  ✓ Conditions with complex logic
  ✓ Single variable checks
  ✓ Python < 3.10 (no match-case)

IN FASTAPI + PYDANTIC:
  - Process different request types:
    match request:
        case CreateRequest(name=name, email=email):
            # Handle create
        case UpdateRequest(id=id, data=data):
            # Handle update
        case DeleteRequest(id=id):
            # Handle delete

  - Validate request body structure:
    match data:
        case {"type": "user", "data": user_data}:
            return process_user(user_data)
        case {"type": "admin", "data": admin_data}:
            return process_admin(admin_data)

Example: Route handler
  @app.post("/process")
  async def process(data: dict) -> dict:
      match data:
          case {"action": "create", "name": name}:
              return {"status": "created", "name": name}
          case {"action": "delete", "id": id_val}:
              return {"status": "deleted", "id": id_val}
          case _:
              raise ValueError("Invalid request")
"""

print("\n🚀 match-case in Production:")
print("  - Process structured data (API requests, responses)")
print("  - Validate and extract in one step")
print("  - Cleaner than deep if/elif nesting")
print("  - Perfect for state machines and workflows")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Create match-case for traffic light (red/yellow/green)
2. Add sequence pattern: match [first, second, third]
3. Add dict pattern: match user with name and optional email
4. Add guard: case age if age >= 18
5. Create dataclass and match against it

Example:
  match color:
      case "red":
          return "stop"
      case "yellow":
          return "caution"
      case "green":
          return "go"
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
BASIC PATTERNS:
  ✓ match value: case pattern: matches literal values
  ✓ case pattern | pattern: matches multiple patterns
  ✓ case variable: captures any value
  ✓ case _: default case (like else)

SEQUENCE PATTERNS:
  ✓ case [a, b, c]: match list structure
  ✓ case [first, *middle, last]: capture with rest
  ✓ case (): match empty tuple

MAPPING PATTERNS:
  ✓ case {"key": value}: match dict structure
  ✓ case {"key": value, **rest}: capture remaining

GUARDS:
  ✓ case pattern if condition: add validation

CLASS PATTERNS:
  ✓ case ClassName(attr=value): match object attributes

WHEN TO USE:
  ✓ Use match-case for pattern matching & structure validation
  ✓ Use if/elif for simple conditions
  ✓ Requires Python 3.10+

Next lesson: Functions (defining, parameters, returns)
"""


# ============================================================================
# This block only runs when you execute: python 04_match_case.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 04_match_case.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 Basic Pattern Matching:")
    print(f"Monday: {get_day_type('Monday')}")
    print(f"Saturday: {get_day_type('Saturday')}")
    
    print("\n🔄 Sequence Patterns:")
    print(f"Origin: {process_point((0, 0))}")
    print(f"Point (3, 4): {process_point((3, 4))}")
    
    print("\n🔑 Mapping Patterns:")
    user = {"name": "Alice", "age": 30, "email": "alice@example.com"}
    print(f"User: {process_user(user)}")
    
    print("\n✅ Pattern Matching Complete!")
