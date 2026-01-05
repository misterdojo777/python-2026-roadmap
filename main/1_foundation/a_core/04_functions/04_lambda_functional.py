"""
Lambda & Functional Programming - Foundation Lesson 5d
======================================================

Master anonymous functions and functional patterns.

🎯 Learning Objectives:
  ✓ Understand lambda (anonymous functions)
  ✓ Use lambda in map(), filter(), sorted()
  ✓ Know when lambda is appropriate
  ✓ Understand functional programming concepts
  ✓ Use higher-order functions
  ✓ Apply in production code (FastAPI, sorting, filtering)

⏱️ Time: 20 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-5 (Variables, Types, Data Structures, Control Flow, Functions)
"""

# ============================================================================
# CHECKPOINT 1: Lambda — Anonymous Functions
# ============================================================================
"""
LAMBDA: Unnamed function in one line.

Syntax: lambda parameters: expression

Returns: The result of expression (implicit return)

Use: When you need a simple function once (callbacks, sorting, filtering)

Equivalent:
  lambda x: x * 2
  
  def multiply(x):
      return x * 2
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Simple lambda
square = lambda x: x ** 2
print(f"square(5) = {square(5)}")  # 25

# Lambda with multiple parameters
add = lambda x, y: x + y
print(f"add(3, 4) = {add(3, 4)}")  # 7

# Lambda with default parameter
greet = lambda name, greeting="Hello": f"{greeting}, {name}!"
print(f"greet('Alice') = {greet('Alice')}")
print(f"greet('Bob', 'Hi') = {greet('Bob', 'Hi')}")

# Lambda with condition (ternary)
max_val = lambda a, b: a if a > b else b
print(f"max_val(5, 3) = {max_val(5, 3)}")

# ⚠️ LAMBDA LIMITS:
# Only one expression (no multiple statements)
# If you need: if/else, loops, etc., use def instead

# ❌ WRONG: Can't put multiple lines in lambda
# lambda x: x = 5; return x  # SyntaxError

# ✓ RIGHT: Use def for complex logic
def complex_function(x):
    if x < 0:
        return 0
    elif x > 100:
        return 100
    else:
        return x


# ============================================================================
# CHECKPOINT 2: map() — Transform Every Item
# ============================================================================
"""
MAP: Apply function to every item in collection.

  map(function, iterable)  → Apply function to each item

Returns: Iterator (lazy), so often convert to list
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# map with lambda
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"Squared: {squared}")  # [1, 4, 9, 16, 25]

# map with regular function
def double(x):
    return x * 2

doubled = list(map(double, numbers))
print(f"Doubled: {doubled}")  # [2, 4, 6, 8, 10]

# map with multiple iterables
nums1 = [1, 2, 3]
nums2 = [10, 20, 30]
added = list(map(lambda x, y: x + y, nums1, nums2))
print(f"Added: {added}")  # [11, 22, 33]

# Practical: Convert strings to integers
str_numbers = ["1", "2", "3", "4", "5"]
int_numbers = list(map(int, str_numbers))
print(f"Converted: {int_numbers}")  # [1, 2, 3, 4, 5]

# ✓ BETTER: Use list comprehension (more Pythonic)
squared_comp = [x ** 2 for x in numbers]
print(f"Comprehension: {squared_comp}")


# ============================================================================
# CHECKPOINT 3: filter() — Keep Only Matching Items
# ============================================================================
"""
FILTER: Keep only items where function returns True.

  filter(function, iterable)  → Keep items where function(item) is True

Returns: Iterator (lazy), so often convert to list
"""

# 🎮 TRY IT: Select and run with Shift+Enter

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# filter with lambda
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Evens: {evens}")  # [2, 4, 6, 8, 10]

# filter with regular function
def is_positive(x):
    return x > 0

positives = list(filter(is_positive, numbers))
print(f"Positives: {positives}")

# Practical: Filter list of dicts
users = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35},
]

adults = list(filter(lambda u: u["age"] >= 30, users))
print(f"Adults 30+: {adults}")

# ✓ BETTER: Use list comprehension (more Pythonic)
evens_comp = [x for x in numbers if x % 2 == 0]
print(f"Evens (comprehension): {evens_comp}")


# ============================================================================
# CHECKPOINT 4: sorted() with Custom Key
# ============================================================================
"""
SORTED: Sort collection with custom logic.

  sorted(iterable, key=function)  → Sort by function result

Key function:
  - Takes one item
  - Returns value to sort by
  - Items sorted by this value
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Sort with lambda
words = ["banana", "pie", "Washington", "book"]
by_length = sorted(words, key=lambda w: len(w))
print(f"By length: {by_length}")  # ['pie', 'book', 'banana', 'Washington']

by_alpha = sorted(words, key=lambda w: w.lower())
print(f"Alphabetically: {by_alpha}")

# Sort dicts
users = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35},
]

by_age = sorted(users, key=lambda u: u["age"])
print(f"By age: {by_age}")

by_name = sorted(users, key=lambda u: u["name"])
print(f"By name: {by_name}")

# Multiple sort criteria (tuple key)
products = [
    {"name": "apple", "price": 1.0, "stock": 10},
    {"name": "banana", "price": 0.5, "stock": 20},
    {"name": "orange", "price": 0.8, "stock": 5},
]

# Sort by price, then by stock
by_price_stock = sorted(
    products,
    key=lambda p: (p["price"], p["stock"]),
)
print(f"By price then stock: {by_price_stock}")

# Reverse sort
by_price_desc = sorted(users, key=lambda u: u["age"], reverse=True)
print(f"By age (descending): {by_price_desc}")


# ============================================================================
# CHECKPOINT 5: reduce() — Aggregate to Single Value
# ============================================================================
"""
REDUCE: Combine all items into one value.

Needs import: from functools import reduce

  reduce(function, iterable)  → Combine all items

Function takes (accumulated, current) and returns new accumulated value.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

from functools import reduce

numbers = [1, 2, 3, 4, 5]

# Sum using reduce
total = reduce(lambda acc, x: acc + x, numbers)
print(f"Sum: {total}")  # 15

# Product using reduce
product = reduce(lambda acc, x: acc * x, numbers)
print(f"Product: {product}")  # 120

# Max using reduce
maximum = reduce(lambda acc, x: x if x > acc else acc, numbers)
print(f"Max: {maximum}")  # 5

# Practical: Merge dicts
dicts = [
    {"a": 1},
    {"b": 2},
    {"c": 3},
]

merged = reduce(lambda acc, d: {**acc, **d}, dicts)
print(f"Merged: {merged}")  # {'a': 1, 'b': 2, 'c': 3}

# ✓ NOTE: For simple operations, use built-ins:
print(f"Sum (built-in): {sum(numbers)}")
print("Product (better with loop or math.prod)")


# ============================================================================
# CHECKPOINT 6: Production Context — When to Use Lambda
# ============================================================================
"""
USE LAMBDA:
  ✓ Simple one-liner (sorting, filtering)
  ✓ Callback for sorting/grouping
  ✓ map/filter with simple logic
  ✓ Brief, readable expression

AVOID LAMBDA:
  ✗ Multiple statements (use def)
  ✗ Complex logic (use def)
  ✗ If it needs comments (use def with docstring)
  ✗ More than ~30 characters (use def)

BEST PRACTICE: Use list comprehension over map/filter

  ❌ map(lambda x: x*2, lst)
  ✓  [x*2 for x in lst]
  
  ❌ filter(lambda x: x > 5, lst)
  ✓  [x for x in lst if x > 5]

IN FASTAPI:
  - sorted() with lambda for ordering results
  - filter() with lambda for conditional logic
  - Mostly: use comprehensions instead
  
  Example:
    users = [...]
    # Sort by name
    sorted_users = sorted(users, key=lambda u: u.name)
    
    # Filter active
    active = [u for u in users if u.active]  # Prefer this
"""

print("\n🚀 Lambda Best Practices:")
print("  - Use for simple one-liners (sorting, filtering)")
print("  - Prefer list comprehensions over map/filter")
print("  - Use def for complex logic")
print("  - Use sorted(key=...) for custom sorting")
print("  - Use reduce rarely (usually use sum, max, min, or loops)")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Sort list of numbers by absolute value (distance from 0)
   numbers = [-5, 3, -1, 8, -2]
   sorted_abs = sorted(numbers, key=...)
   # Expected: [-1, -2, 3, -5, 8]

2. Filter list of dicts to keep only active items
   items = [{"name": "A", "active": True}, ...]
   active = [x for x in items if x["active"]]

3. Transform list of strings to integers
   strs = ["1", "2", "3"]
   nums = list(map(int, strs))
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
LAMBDA:
  ✓ Anonymous function: lambda x: x * 2
  ✓ Single expression, implicit return
  ✓ Use for simple operations
  ✗ Don't use for complex logic

FUNCTIONAL PROGRAMMING:
  ✓ map(func, iterable) — transform all items
  ✓ filter(func, iterable) — keep matching items
  ✓ sorted(iterable, key=func) — sort with custom logic
  ✓ reduce(func, iterable) — combine to single value

BEST PRACTICES:
  ✓ Use list comprehension over map/filter
  ✓ Use sorted(key=...) for sorting
  ✓ Use def instead of lambda for complexity
  ✓ Lambda should be ~30 chars max
  ✓ Prefer readability over cleverness

AVOID:
  ✗ Nested lambdas (unreadable)
  ✗ Lambda with multiple statements
  ✗ Storing lambda in global (use def instead)
  ✗ Overusing reduce (usually simpler alternatives)

Next Lesson: Classes & OOP (already revamped in earlier checkpoints)
"""


# ============================================================================
# This block only runs when you execute: python 04_lambda_functional.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 04_lambda_functional.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 Lambda Functions:")
    square = lambda x: x ** 2
    print(f"square(5) = {square(5)}")
    
    print("\n🔄 map() & filter():")
    numbers = [1, 2, 3, 4, 5]
    squared = list(map(lambda x: x**2, numbers))
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"Squared: {squared}")
    print(f"Evens: {evens}")
    
    print("\n📍 sorted() with key:")
    words = ["banana", "pie", "a"]
    by_len = sorted(words, key=lambda w: len(w))
    print(f"By length: {by_len}")
    
    print("\n⚡ reduce():")
    from functools import reduce
    total = reduce(lambda a, b: a + b, numbers)
    print(f"Sum: {total}")
    
    print("\n✅ Lambda & Functional Complete!")
