"""
Variables & Basic Types - Foundation Lesson 1
==============================================

Learn Python's fundamental building blocks.

🎯 Learning Objectives:
  ✓ Understand variables and type hints
  ✓ Master basic types (int, float, str, bool, None)
  ✓ Learn why type hints matter for Pydantic
  ✓ Follow PEP 8 naming conventions
  ✓ Understand immutability concepts

⏱️ Time: 20 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: None (start here!)
"""

# ============================================================================
# CHECKPOINT 1: What are Variables?
# ============================================================================
"""
A variable is a named container for a value.

Python variables:
  - Don't need to declare type beforehand (dynamic)
  - But CAN have type hints (modern best practice)
  - Store values in memory

Real-world analogy:
  - Variable name = a labeled box
  - Value = what's inside the box
  - Type hint = note on what SHOULD be in the box (for you and tools)
"""

# 🎮 TRY IT: Select and run with Shift+Enter
name = "Alice"  # Without type hint
age: int = 30   # With type hint (modern style)
height: float = 5.7

print(f"Name: {name}, Age: {age}, Height: {height}")


# ============================================================================
# CHECKPOINT 2: Type Hints & Why They Matter
# ============================================================================
"""
Type hints are OPTIONAL in Python but CRUCIAL for:
  1. IDE autocomplete (vs Code Pylance, PyCharm)
  2. Static type checkers (mypy, Pylance) — catch bugs before running
  3. PYDANTIC VALIDATION — data validation framework we'll use later

Type hints don't enforce types at runtime — they're promises to tools:
  "This variable will always be a string, trust me."
"""

# 🎮 TRY IT: Select and run with Shift+Enter
user_count: int = 100
price: float = 19.99
active: bool = True
message: str = "Hello, Python!"

print(f"count={user_count} (type: {type(user_count).__name__})")
print(f"price={price} (type: {type(price).__name__})")
print(f"active={active} (type: {type(active).__name__})")
print(f"message={message} (type: {type(message).__name__})")


# ============================================================================
# CHECKPOINT 3: The Five Basic Types
# ============================================================================
"""
Every value in Python belongs to a type. Here are the five most common:

1. int     → whole numbers
2. float   → decimal numbers
3. str     → text
4. bool    → True/False
5. None    → "nothing" or "absence of value"
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# int - integers
count: int = 42
negative: int = -100
large: int = 1_000_000  # Underscores for readability
binary: int = 0b1010    # Binary literal (= 10)
hex_num: int = 0xFF     # Hex literal (= 255)

print(f"Integers: {count}, {negative}, {large}, {binary}, {hex_num}")

# float - decimals
price: float = 19.99
scientific: float = 1.5e3  # Scientific notation (1500.0)
pi: float = 3.14159

print(f"Floats: {price}, {scientific}, {pi}")

# str - text (strings)
greeting: str = "Hello, World!"
multiline: str = """Line 1
Line 2
Line 3"""

print(f"String: {greeting}")

# bool - True/False
is_active: bool = True
is_admin: bool = False

print(f"Boolean: is_active={is_active}, is_admin={is_admin}")

# None - absence of value
result: None = None
optional_value: str | None = None

print(f"None: {result}, optional: {optional_value}")


# ============================================================================
# CHECKPOINT 4: String Operations & f-strings
# ============================================================================
"""
Strings are powerful in Python. Use f-strings (formatted string literals)
for modern, readable string interpolation.

Old way: "Hello " + name + "!"
New way: f"Hello {name}!"  ← Much cleaner!
"""

# 🎮 TRY IT: Select and run with Shift+Enter
first_name: str = "John"
last_name: str = "Doe"
age: int = 30

# f-string (BEST WAY)
full_info: str = f"{first_name} {last_name} is {age} years old"
print(full_info)

# f-string with expressions
result: str = f"2 + 2 = {2 + 2}"
print(result)

# f-string with formatting
price: float = 19.99
formatted: str = f"Price: ${price:.2f}"  # .2f = 2 decimal places
print(formatted)


# ============================================================================
# CHECKPOINT 5: Type Conversions (and Error Handling)
# ============================================================================
"""
Convert between types with int(), float(), str(), bool().

IMPORTANT: Conversions can fail! If they do, an exception is raised.
We catch it with try/except (covered in Lesson 06).
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Successful conversions
num_str: str = "42"
num_int: int = int(num_str)  # "42" → 42
print(f"Converted '{num_str}' to {num_int} (type: {type(num_int).__name__})")

price_str: str = "19.99"
price_float: float = float(price_str)
print(f"Converted '{price_str}' to {price_float}")

to_string: str = str(100)
print(f"Converted int to string: '{to_string}'")

# What happens if conversion fails?
# 🎮 UNCOMMENT and run the next 3 lines to see the error:
# try:
#     bad_int = int("not-a-number")
# except ValueError as e:
#     print(f"Conversion failed: {e}")


# ============================================================================
# CHECKPOINT 6: Naming Conventions (PEP 8)
# ============================================================================
"""
Python has style guidelines (PEP 8). Follow them for readable code:

- Variables/functions: snake_case (lowercase, underscores)
- Constants: UPPER_SNAKE_CASE
- Classes: PascalCase (covered in Lesson 05)
- Private variables: prefix with _ (e.g., _internal)

Good names make code self-documenting. Bad names confuse everyone.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Good: descriptive, snake_case
user_count: int = 150
max_temperature: float = 98.6
is_valid: bool = True
database_url: str = "postgresql://localhost/mydb"

# Constants: UPPER_SNAKE_CASE
MAX_CONNECTIONS: int = 100
API_KEY: str = "secret-key-here"
DEFAULT_TIMEOUT: float = 30.0

print(f"Config: max={MAX_CONNECTIONS}, timeout={DEFAULT_TIMEOUT}")


# ============================================================================
# CHECKPOINT 7: Production Context — Why This Matters for Pydantic
# ============================================================================
"""
In the real world, you'll use Pydantic (data validation framework):

  from pydantic import BaseModel
  
  class User(BaseModel):
      name: str
      age: int
      email: str
  
  user = User(name="Alice", age=30, email="alice@example.com")

Pydantic:
  ✓ Uses your type hints to validate data
  ✓ Converts types automatically (JSON string "42" → int 42)
  ✓ Raises validation errors if types don't match
  ✓ Powers FastAPI request/response models

So these type hints aren't just comments — they're a CONTRACT that
frameworks like Pydantic use to keep your data safe.
"""

print("\n💡 Why type hints matter:")
print("  - Pydantic validates against your type hints")
print("  - FastAPI uses them to generate API docs")
print("  - Your IDE catches errors BEFORE running code")
print("  - Future you will understand the code better")


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
✓ Variables are named containers for values
✓ Type hints are modern best practice (use them!)
✓ Five basic types: int, float, str, bool, None
✓ Use f-strings for readable string formatting
✓ Conversions can fail (try/except covers this)
✓ Follow PEP 8 naming: snake_case for variables, UPPER_SNAKE_CASE for constants
✓ Type hints enable Pydantic validation, IDE support, and static analysis

Next lesson: Type Hints in depth & static analysis with mypy
"""


if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 01_basics.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 Variables with Type Hints:")
    name: str = "Alice"
    age: int = 30
    height: float = 1.75
    is_student: bool = True
    
    print(f"{name}, age {age}, height {height}m, student: {is_student}")
    
    print("\n🔄 Type Conversions:")
    num_str = "42"
    num_int = int(num_str)
    print(f"Converted '{num_str}' to integer: {num_int}")
    
    print("\n📝 F-string Formatting:")
    price = 19.99
    quantity = 5
    total = price * quantity
    print(f"Price: ${price:.2f}, Quantity: {quantity}, Total: ${total:.2f}")
    
    print("\n✅ Type Hints Matter!")
    print("  These enable Pydantic validation, IDE autocomplete, and static analysis.")
