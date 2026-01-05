"""
Basic Functions - Foundation Lesson 5a
=======================================

Master function definition, parameters, and returns.

🎯 Learning Objectives:
  ✓ Define and call functions
  ✓ Understand parameters and arguments
  ✓ Use default parameters
  ✓ Understand return values
  ✓ Use type hints for parameters and returns
  ✓ Write docstrings
  ✓ Handle errors in functions
  ✓ Apply guards and validation patterns

⏱️ Time: 25 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-4 (Variables, Types, Data Structures, Control Flow)
"""

# ============================================================================
# CHECKPOINT 1: Defining & Calling Functions
# ============================================================================
"""
FUNCTION: A reusable block of code.

Syntax:
  def function_name(parameters):
      '''Docstring: what it does'''
      # Code goes here
      return value

Benefits:
  ✓ Reuse code (DRY: Don't Repeat Yourself)
  ✓ Organize code into logical chunks
  ✓ Make code more testable
  ✓ Make code more readable
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Define a simple function
def greet(name):
    """Greet someone by name."""
    print(f"Hello, {name}!")

# Call the function
greet("Alice")
greet("Bob")

# Function that returns a value
def add(a, b):
    """Add two numbers."""
    return a + b

result = add(5, 3)
print(f"5 + 3 = {result}")

# Function with no return (implicitly returns None)
def announce(message):
    """Print a message."""
    print(f"Announcement: {message}")

announce("Function lesson!")


# ============================================================================
# CHECKPOINT 2: Type Hints & Docstrings
# ============================================================================
"""
TYPE HINTS: Tell Python (and tools) what types to expect.

  def function(param: type) -> return_type:
      '''Docstring'''

Docstring: Explain WHAT function does, HOW to use it, WHAT it returns.

Format:
  '''One-line summary.
  
  Longer description if needed.
  
  Args:
      param1: Description
      param2: Description
  
  Returns:
      What it returns and type
      
  Example:
      >>> function(1)
      2
  '''
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def multiply(a: int, b: int) -> int:
    """
    Multiply two integers.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        Product of a and b
    
    Example:
        >>> multiply(3, 4)
        12
    """
    return a * b

print(multiply(3, 4))

def greet_user(name: str, age: int | None = None) -> str:
    """
    Create greeting with optional age.
    
    Args:
        name: User's name
        age: User's age (optional)
    
    Returns:
        Greeting string
    """
    if age:
        return f"Hello, {name}! You are {age} years old."
    return f"Hello, {name}!"

print(greet_user("Alice", 30))
print(greet_user("Bob"))


# ============================================================================
# CHECKPOINT 3: Parameters & Default Values
# ============================================================================
"""
PARAMETERS: Variables that function accepts.

ARGUMENTS: Values passed to function.

DEFAULT PARAMETER: Has a default value if not provided.

Syntax: def func(required_param, default_param=value):
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def configure_server(
    host: str,
    port: int = 8000,
    debug: bool = False,
    workers: int = 4,
) -> str:
    """Configure server with defaults."""
    return f"Server: {host}:{port}, debug={debug}, workers={workers}"

# Call with different combinations
print(configure_server("localhost"))
print(configure_server("localhost", 5000))
print(configure_server("localhost", 5000, True))
print(configure_server("localhost", port=9000, debug=True))

# ⚠️ GOTCHA: Mutable defaults
def bad_function(items=[]):
    """WRONG: Mutable default gets reused!"""
    items.append("new")
    return items

print(f"\nbad_function() first call: {bad_function()}")
print(f"bad_function() second call: {bad_function()}")  # [['new', 'new']] — oops!

# ✓ RIGHT: Use None instead
def good_function(items=None):
    """RIGHT: Create new list each time."""
    if items is None:
        items = []
    items.append("new")
    return items

print(f"\ngood_function() first call: {good_function()}")
print(f"good_function() second call: {good_function()}")  # ['new'] — correct!


# ============================================================================
# CHECKPOINT 4: Return Values & Multiple Returns
# ============================================================================
"""
RETURN: Exit function and send back a value.

  return value          → Return single value
  return value1, value2 → Return tuple (multiple values)
  return                → Return None
  (no return)           → Also returns None

Tuple unpacking: a, b = func()  # Unpack returned tuple
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Single return
def square(x: int) -> int:
    """Return square of number."""
    return x ** 2

print(f"square(5) = {square(5)}")

# Multiple returns (as tuple)
def divmod_custom(a: int, b: int) -> tuple[int, int]:
    """
    Divide and get quotient and remainder.
    
    Returns:
        (quotient, remainder)
    """
    quotient = a // b
    remainder = a % b
    return quotient, remainder

q, r = divmod_custom(17, 5)
print(f"17 / 5: quotient={q}, remainder={r}")

# Unpack all at once
result = divmod_custom(20, 3)
print(f"20 / 3: {result}")

# Optional return (None)
def find_user(user_id: int) -> dict[str, str] | None:
    """Find user by ID, return None if not found."""
    users = {1: {"name": "Alice"}, 2: {"name": "Bob"}}
    return users.get(user_id)

user = find_user(1)
if user:
    print(f"Found user: {user}")
else:
    print("User not found")


# ============================================================================
# CHECKPOINT 5: Input Validation & Guards
# ============================================================================
"""
GUARD: Check preconditions at function start.

Pattern:
  1. Check if input is valid
  2. If not, raise error or return error value
  3. If valid, process normally

This makes code clearer and safer!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def divide(a: float, b: float) -> float:
    """
    Divide a by b with validation.
    
    Raises:
        ValueError: If b is zero
    """
    # GUARD: Check invalid input
    if b == 0:
        raise ValueError("Cannot divide by zero")
    
    # Safe to proceed
    return a / b

print(f"10 / 2 = {divide(10, 2)}")

try:
    divide(10, 0)
except ValueError as e:
    print(f"Error: {e}")

# Process user with validation
def process_user(user_data: dict[str, str]) -> str:
    """Process user data with full validation."""
    
    # GUARD: Check required fields
    if not user_data.get("name"):
        raise ValueError("Name is required")
    
    if not user_data.get("email"):
        raise ValueError("Email is required")
    
    # GUARD: Validate format
    email = user_data["email"]
    if "@" not in email:
        raise ValueError("Invalid email format")
    
    # All valid, process
    name = user_data["name"]
    return f"Processing user: {name}"

try:
    result = process_user({"name": "Alice", "email": "alice@example.com"})
    print(f"✓ {result}")
except ValueError as e:
    print(f"✗ Validation error: {e}")

try:
    process_user({"name": "Bob"})  # Missing email
except ValueError as e:
    print(f"✗ Validation error: {e}")


# ============================================================================
# CHECKPOINT 6: Naming Conventions & Code Organization
# ============================================================================
"""
NAMING:
  ✓ Use descriptive names: calculate_total, get_user_by_id
  ✗ Avoid: func1, do_stuff, x

ORGANIZATION:
  ✓ One responsibility per function
  ✓ Return early (guards)
  ✓ Keep functions small (< 20 lines ideally)
  ✓ Test-friendly (easy to test)
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def calculate_total_price(
    items: list[float],
    tax_percent: float = 8.0,
    discount_percent: float = 0.0,
) -> float:
    """
    Calculate total price with tax and discount.
    
    Args:
        items: List of item prices
        tax_percent: Tax percentage (default 8%)
        discount_percent: Discount percentage (default 0%)
    
    Returns:
        Total price
    """
    # GUARD: Validate inputs
    if not items:
        return 0.0
    
    if tax_percent < 0 or tax_percent > 100:
        raise ValueError("Tax must be 0-100")
    
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount must be 0-100")
    
    # Calculate
    subtotal = sum(items)
    tax = subtotal * (tax_percent / 100)
    discount = subtotal * (discount_percent / 100)
    return subtotal + tax - discount

# Use it
items = [10.0, 20.0, 15.0]
total = calculate_total_price(items)
print(f"Total (no tax/discount): ${total:.2f}")

total_with_tax = calculate_total_price(items, tax_percent=8.0)
print(f"Total (with 8% tax): ${total_with_tax:.2f}")

total_with_discount = calculate_total_price(items, discount_percent=10.0)
print(f"Total (with 10% discount): ${total_with_discount:.2f}")


# ============================================================================
# CHECKPOINT 7: Error Handling in Functions
# ============================================================================
"""
Functions should:
  1. Validate inputs (guards)
  2. Raise exceptions for invalid states
  3. Provide helpful error messages
  4. Document what exceptions they raise

Common exceptions:
  ValueError  → Invalid value
  TypeError   → Wrong type
  KeyError    → Missing dict key
  IndexError  → List index out of range
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def parse_age(age_str: str) -> int:
    """
    Parse age string to integer with validation.
    
    Args:
        age_str: Age as string (e.g., "25")
    
    Returns:
        Age as integer
    
    Raises:
        ValueError: If age is not numeric or out of range
    """
    try:
        age = int(age_str)
    except ValueError:
        raise ValueError(f"Age must be numeric, got: {age_str}")
    
    if age < 0 or age > 150:
        raise ValueError(f"Age must be 0-150, got: {age}")
    
    return age

# Test
try:
    age1 = parse_age("25")
    print(f"Parsed age: {age1}")
except ValueError as e:
    print(f"Error: {e}")

try:
    age2 = parse_age("invalid")
except ValueError as e:
    print(f"Error: {e}")

try:
    age3 = parse_age("200")
except ValueError as e:
    print(f"Error: {e}")


# ============================================================================
# CHECKPOINT 8: Production Context — Functions in FastAPI
# ============================================================================
"""
In FastAPI, functions ARE your route handlers:

  @app.get("/users/{user_id}")
  async def get_user(user_id: int) -> User:
      '''FastAPI uses type hints for:
      - Path parameters
      - Query parameters
      - Request body validation
      - Response body validation
      - API documentation generation
      '''
      # Validate
      if user_id < 0:
          raise HTTPException(400, "Invalid user ID")
      
      # Get from database
      user = db.get(user_id)
      if not user:
          raise HTTPException(404, "User not found")
      
      return user

Key patterns:
  1. Type hints → FastAPI validates automatically
  2. Guards → Check preconditions, raise errors
  3. Return types → FastAPI validates response
  4. Docstrings → Appear in API docs

Example:
  def process_request(request: CreateUserRequest) -> UserResponse:
      '''Create new user.'''
      # Pydantic validates request structure
      # Our job: process and return response
      user = User(name=request.name, email=request.email)
      db.add(user)
      return UserResponse(id=user.id, name=user.name)
"""

print("\n🚀 Functions in Production:")
print("  - Type hints enable automatic validation")
print("  - Guards check preconditions early")
print("  - Return types are validated")
print("  - Docstrings become API docs")
print("  - Exceptions become HTTP errors")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Create function: calculate_discount(price, discount_percent)
2. Add type hints and docstring
3. Validate: price >= 0, discount 0-100
4. Return discounted price
5. Handle errors gracefully
6. Test with valid and invalid inputs

Example:
  calculate_discount(100.0, 10.0) → 90.0
  calculate_discount(100.0, 150.0) → ValueError: "Discount must be 0-100"
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
FUNCTION BASICS:
  ✓ def name(params) -> return_type:
  ✓ Type hints for parameters and returns
  ✓ Docstrings explain what function does
  ✓ return value sends value back

DEFAULT PARAMETERS:
  ✓ def func(required, optional=default):
  ✓ Use None for mutable defaults
  ✓ Call with positional or keyword args

MULTIPLE RETURNS:
  ✓ return a, b returns tuple
  ✓ a, b = func() unpacks tuple

BEST PRACTICES:
  ✓ Use guards for input validation
  ✓ Raise exceptions for invalid states
  ✓ Validate preconditions first
  ✓ Keep functions small and focused
  ✓ Use descriptive names
  ✓ Document with docstrings

IN FASTAPI:
  ✓ Type hints = automatic validation
  ✓ Docstrings = API documentation
  ✓ Exceptions = HTTP errors
  ✓ Guards = precondition checks

Next lesson: Args, Kwargs, and flexible parameters
"""


# ============================================================================
# This block only runs when you execute: python 01_basic_functions.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 01_basic_functions.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 Function Definition & Calls:")
    def add(a: int, b: int) -> int:
        return a + b
    print(f"add(5, 3) = {add(5, 3)}")
    
    print("\n⚙️  Default Parameters:")
    def greet(name: str, greeting: str = "Hello") -> str:
        return f"{greeting}, {name}!"
    print(f"{greet('Alice')}")
    print(f"{greet('Bob', 'Hi')}")
    
    print("\n🔄 Multiple Returns:")
    def get_name_age() -> tuple[str, int]:
        return ("Alice", 30)
    name, age = get_name_age()
    print(f"{name} is {age} years old")
    
    print("\n✅ Function Complete!")
