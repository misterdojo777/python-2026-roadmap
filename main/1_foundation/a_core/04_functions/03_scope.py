"""
Scope - Foundation Lesson 5c
=============================

Master variable scope and namespace.

🎯 Learning Objectives:
  ✓ Understand scope: local, enclosing, global, built-in (LEGB)
  ✓ Know where variables are accessible
  ✓ Use global and nonlocal keywords
  ✓ Avoid common scope mistakes
  ✓ Understand closures
  ✓ Apply scope in production code

⏱️ Time: 20 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-5 (Variables, Types, Data Structures, Control Flow, Functions)
"""

# ============================================================================
# CHECKPOINT 1: The LEGB Rule — Variable Scope
# ============================================================================
"""
Python looks for variables in this order (LEGB):

  L - Local: Inside current function
  E - Enclosing: Inside outer function (closures)
  G - Global: At module level
  B - Built-in: Python's built-in names (print, len, etc.)

Once found, Python stops looking (doesn't check next level).
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Global variable
message = "I'm global"

def print_message():
    """Print message (using global scope)."""
    print(message)  # Finds 'message' in global scope

print_message()  # I'm global

# Local variable shadows global
def shadow_global():
    """Create local variable with same name."""
    message = "I'm local"
    print(message)  # Finds 'message' in local scope first

shadow_global()  # I'm local
print(message)   # I'm global (unchanged)

# Built-in scope
def use_builtin():
    """Use built-in functions."""
    result = len("hello")  # len is built-in
    return result

print(f"len('hello') = {use_builtin()}")


# ============================================================================
# CHECKPOINT 2: Local Scope & Function Isolation
# ============================================================================
"""
LOCAL SCOPE: Variables created inside function.

  - Only exist inside function
  - Lost when function returns
  - Don't affect outside code
  - Each call has its own local scope
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def create_name(first: str, last: str) -> str:
    """Create full name (local variables)."""
    full = f"{first} {last}"  # Local variable
    return full

result = create_name("Alice", "Smith")
print(f"Result: {result}")

# 'full' doesn't exist outside function
# print(full)  # NameError: name 'full' is not defined

# Each call has separate local scope
def counter():
    """Count with local variable."""
    count = 0
    count += 1
    return count

print(f"First call: {counter()}")   # 1
print(f"Second call: {counter()}")  # 1 (NOT 2!)
# Each call starts fresh with count=0


# ============================================================================
# CHECKPOINT 3: Global Scope & The global Keyword
# ============================================================================
"""
GLOBAL: Variables at module level.

GLOBAL KEYWORD: Modify global variable inside function.

  def func():
      global var  # Tell Python: I want to modify the global var
      var = new_value

⚠️ AVOID when possible! Functions shouldn't have side effects.
   Better: return values, pass parameters.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Global variable
counter = 0

# Read global variable (no keyword needed)
def read_global():
    print(f"Global counter: {counter}")

read_global()  # Global counter: 0

# MODIFY global variable (need global keyword)
def increment_global():
    global counter
    counter += 1

print(f"Before: {counter}")
increment_global()
print(f"After: {counter}")

# ⚠️ WITHOUT global keyword (creates local, doesn't modify global)
def bad_increment():
    # counter += 1  # ERROR: local variable referenced before assignment
    # Without 'global counter', Python thinks counter is local
    pass

# ✓ BETTER: Return new value instead of modifying global
def increment_better(num: int) -> int:
    return num + 1

counter = increment_better(counter)
print(f"Better way: {counter}")


# ============================================================================
# CHECKPOINT 4: Enclosing Scope & Closures
# ============================================================================
"""
ENCLOSING SCOPE: Variables in outer function (closures).

Inner function can access outer function's variables.
Perfect for factory functions and decorators.

NONLOCAL KEYWORD: Modify enclosing variable (like global but for outer function).
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Closure: inner function uses outer function's variable
def make_multiplier(factor: int):
    """Factory that returns a multiplier function."""
    def multiply(x: int) -> int:
        return x * factor  # factor is from outer scope
    return multiply

times_3 = make_multiplier(3)
times_5 = make_multiplier(5)

print(f"times_3(10) = {times_3(10)}")  # 30
print(f"times_5(10) = {times_5(10)}")  # 50

# Each returned function remembers its own factor

# NONLOCAL: Modify outer function's variable
def make_counter():
    """Factory that returns a counter function."""
    count = 0
    
    def increment():
        nonlocal count  # Access outer function's count
        count += 1
        return count
    
    return increment

counter1 = make_counter()
counter2 = make_counter()

print(f"\ncounter1() = {counter1()}")  # 1
print(f"counter1() = {counter1()}")  # 2
print(f"counter2() = {counter2()}")  # 1 (separate counter!)
print(f"counter1() = {counter1()}")  # 3


# ============================================================================
# CHECKPOINT 5: Common Scope Mistakes
# ============================================================================
"""
MISTAKE 1: Using global when parameter would work
  ❌ Bad: use global var
  ✓ Good: pass as parameter

MISTAKE 2: Modifying mutable defaults
  ❌ def func(items=[]):  # Reused across calls!
  ✓ def func(items=None):  # New each call

MISTAKE 3: Loop variable leaking
  Python: Loop variables don't have scope
  ❌ for i in range(10):
       pass
     print(i)  # i still exists! (= 9)

MISTAKE 4: Assuming closure captures current value
  ❌ for func in [lambda x: x + i for i in range(3)]:
       print(func(10))  # All use i=2 (final value)
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# MISTAKE 2: Mutable default
def bad_append(items=[]):
    items.append("new")
    return items

print(f"First call: {bad_append()}")     # ['new']
print(f"Second call: {bad_append()}")    # ['new', 'new']

# CORRECT: Use None
def good_append(items=None):
    if items is None:
        items = []
    items.append("new")
    return items

print(f"\nFirst call: {good_append()}")   # ['new']
print(f"Second call: {good_append()}")   # ['new']

# MISTAKE 3: Loop variable
for i in range(3):
    print(f"Loop i: {i}")

print(f"After loop, i = {i}")  # i still exists = 2

# CLOSURE CAPTURE (MISTAKE 4)
functions = [lambda x: x + i for i in range(3)]
print("\nLambdas (all use final i=2):")
for func in functions:
    print(f"func(10) = {func(10)}")  # All print 12

# FIX: Use default parameter to capture current value
functions_fixed = [lambda x, i=i: x + i for i in range(3)]
print("\nFixed lambdas:")
for func in functions_fixed:
    print(f"func(10) = {func(10)}")  # Prints 10, 11, 12


# ============================================================================
# CHECKPOINT 6: Production Context — Scope in Real Code
# ============================================================================
"""
GOOD SCOPE PRACTICES:

1. MINIMIZE global variables
   - Use parameters and return values
   - Global is for constants only: MAX_RETRIES = 3

2. USE FUNCTIONS FOR ISOLATION
   - Each function has local scope
   - Reduces bugs (variables can't interfere)

3. CLOSURES FOR FACTORIES
   - make_validator(min, max) → returns validator function
   - Each returned function "remembers" its parameters

4. AVOID NONLOCAL
   - Use parameters/returns instead
   - Exceptions: callbacks, decorators

5. FASTAPI CONTEXT
   - Request context is isolated per request
   - Use dependency injection, not globals
   - Avoid global request state
"""

print("\n🚀 Scope Best Practices:")
print("  1. Minimize global variables (constants only)")
print("  2. Use function parameters and returns")
print("  3. Each function isolated with local scope")
print("  4. Closures for factories and parameterization")
print("  5. Avoid nonlocal except in special cases")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Create factory function: make_range_validator(min_val, max_val)
   - Returns function that validates if value is in range
   - Use closure to capture min/max

2. Test:
   validator_0_100 = make_range_validator(0, 100)
   print(validator_0_100(50))    # True
   print(validator_0_100(150))   # False

3. Create counter with nonlocal that can increment and reset
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
LEGB RULE:
  ✓ L - Local: Inside function
  ✓ E - Enclosing: In outer function (closure)
  ✓ G - Global: Module level
  ✓ B - Built-in: Python's built-ins
  Python searches in this order, stops at first match

LOCAL SCOPE:
  ✓ Variables in function only exist during that call
  ✓ Each call has separate local scope
  ✓ Lost when function returns

GLOBAL SCOPE:
  ✓ Module-level variables
  ✓ Accessible from all functions
  ✓ Use global keyword to modify (avoid!)
  ✓ Use for constants only

ENCLOSING SCOPE:
  ✓ Outer function's variables in closures
  ✓ Inner function "remembers" them
  ✓ Use nonlocal to modify (rare)

BEST PRACTICES:
  ✓ Minimize global variables
  ✓ Use parameters and return values
  ✓ Use closures for factories
  ✓ Each function isolated
  ✓ Avoid side effects

Next lesson: Lambda & Functional Programming
"""


# ============================================================================
# This block only runs when you execute: python 03_scope.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 03_scope.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 LEGB Rule:")
    global_var = "global"
    def show_scope():
        local_var = "local"
        print(f"Global: {global_var}, Local: {local_var}")
    show_scope()
    
    print("\n🔍 Closure (Enclosing Scope):")
    def make_adder(n: int):
        def add(x: int) -> int:
            return x + n
        return add
    add_5 = make_adder(5)
    print(f"add_5(10) = {add_5(10)}")
    
    print("\n⚙️  Nonlocal:")
    def counter_factory():
        count = 0
        def increment():
            nonlocal count
            count += 1
            return count
        return increment
    
    my_counter = counter_factory()
    print(f"Call 1: {my_counter()}, Call 2: {my_counter()}")
    
    print("\n✅ Scope Complete!")
