"""
Comprehensions - Foundation Lesson 4c
======================================

Master concise data transformation with comprehensions.

🎯 Learning Objectives:
  ✓ Understand list comprehensions
  ✓ Use conditionals in comprehensions
  ✓ Create dict comprehensions
  ✓ Create set comprehensions
  ✓ Understand generator expressions
  ✓ Know when comprehensions are better than loops
  ✓ Handle errors with comprehensions
  ✓ Apply in production code

⏱️ Time: 20 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-4 (Variables, Types, Data Structures, Loops, Conditionals)
"""

# ============================================================================
# CHECKPOINT 1: List Comprehensions — Transform & Filter
# ============================================================================
"""
LIST COMPREHENSION: Create a new list by transforming/filtering items.

Syntax: [expression for item in collection]
        [expression for item in collection if condition]

Instead of:
  result = []
  for x in numbers:
      result.append(x * 2)

Use:
  result = [x * 2 for x in numbers]

Much more concise and Pythonic!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Basic transformation
numbers: list[int] = [1, 2, 3, 4, 5]
squared: list[int] = [x ** 2 for x in numbers]
print(f"Original: {numbers}")
print(f"Squared: {squared}")

# With condition (filter)
evens: list[int] = [x for x in numbers if x % 2 == 0]
print(f"Even numbers: {evens}")

# Transform + filter combined
doubled_evens: list[int] = [x * 2 for x in numbers if x % 2 == 0]
print(f"Doubled evens: {doubled_evens}")

# String transformation
words: list[str] = ["hello", "world", "python"]
uppercase: list[str] = [w.upper() for w in words]
print(f"Uppercase: {uppercase}")

# Extract from list of dicts
users: list[dict[str, str | int]] = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35},
]

names: list[str] = [u["name"] for u in users]
adults: list[str] = [u["name"] for u in users if u["age"] >= 30]  # type: ignore

print(f"All names: {names}")
print(f"Adults (30+): {adults}")


# ============================================================================
# CHECKPOINT 2: Nested Comprehensions & Complex Transformations
# ============================================================================
"""
Comprehensions can be nested for 2D data:

  [expression for sublist in list for item in sublist]

Also works with multiple conditions and nested data.

Keep it readable—if too complex, use a regular loop instead!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Flatten nested list
matrix: list[list[int]] = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

flattened: list[int] = [x for row in matrix for x in row]
print(f"Flattened: {flattened}")

# Multiple conditions
numbers1 = [1, 2, 3, 4, 5]
numbers2 = [2, 3, 4, 5, 6]

# Numbers in both lists
common: list[int] = [x for x in numbers1 if x in numbers2]
print(f"Common: {common}")

# Complex transformation
data: list[tuple[str, int]] = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]

# Extract adults (age >= 30), format as strings
formatted: list[str] = [f"{name} ({age})" for name, age in data if age >= 30]
print(f"Formatted adults: {formatted}")


# ============================================================================
# CHECKPOINT 3: Dict Comprehensions
# ============================================================================
"""
DICT COMPREHENSION: Create a dict from data.

Syntax: {key_expr: value_expr for item in collection}
        {key_expr: value_expr for item in collection if condition}

Perfect for:
  - Inverting key-value pairs
  - Building lookup tables
  - Transforming one dict to another
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Create dict from list
words: list[str] = ["apple", "banana", "orange"]
word_lengths: dict[str, int] = {w: len(w) for w in words}
print(f"Word lengths: {word_lengths}")

# Invert dict (swap keys and values)
original: dict[str, int] = {"a": 1, "b": 2, "c": 3}
inverted: dict[int, str] = {v: k for k, v in original.items()}
print(f"Original: {original}")
print(f"Inverted: {inverted}")

# Filter dict items
scores: dict[str, int] = {
    "Alice": 85,
    "Bob": 75,
    "Charlie": 92,
    "David": 68,
}

passing: dict[str, int] = {name: score for name, score in scores.items() if score >= 80}
print(f"Passing students: {passing}")

# Transform dict values
prices: dict[str, float] = {"apple": 1.0, "banana": 0.5, "orange": 0.75}
discounted: dict[str, float] = {item: price * 0.9 for item, price in prices.items()}
print(f"Discounted prices: {discounted}")


# ============================================================================
# CHECKPOINT 4: Set Comprehensions
# ============================================================================
"""
SET COMPREHENSION: Create a set (unique items).

Syntax: {expression for item in collection if condition}

Perfect for:
  - Remove duplicates while transforming
  - Find unique values
  - Set operations on transformed data
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Remove duplicates while transforming
numbers: list[int] = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_doubled: set[int] = {x * 2 for x in numbers}
print(f"Original: {numbers}")
print(f"Unique doubled: {unique_doubled}")

# Extract unique values
users: list[dict[str, str]] = [
    {"name": "Alice", "city": "NYC"},
    {"name": "Bob", "city": "LA"},
    {"name": "Charlie", "city": "NYC"},
    {"name": "David", "city": "Chicago"},
]

cities: set[str] = {u["city"] for u in users}
print(f"Unique cities: {cities}")

# Extract unique lengths
words: list[str] = ["hello", "world", "hi", "bye", "python", "code"]
unique_lengths: set[int] = {len(w) for w in words}
print(f"Unique word lengths: {unique_lengths}")


# ============================================================================
# CHECKPOINT 5: Comprehensions vs. Regular Loops
# ============================================================================
"""
When to use comprehensions vs. loops:

USE COMPREHENSION:
  ✓ Simple transformation (one line)
  ✓ Simple filter (one condition)
  ✓ Building a new collection

USE LOOP:
  ✓ Multiple operations per item
  ✓ Complex logic (multiple conditions/steps)
  ✓ Side effects (printing, modifying other variables)
  ✓ Error handling (try/except)

Readability first! A clear loop beats a complex comprehension.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Example 1: Simple transformation (comprehension is better)
print("Simple transformation:")

# ❌ Too verbose with loop
result_loop = []
for x in [1, 2, 3, 4, 5]:
    result_loop.append(x ** 2)

# ✓ Better with comprehension
result_comp = [x ** 2 for x in [1, 2, 3, 4, 5]]
print(f"Comprehension: {result_comp}")

# Example 2: Complex logic (loop is better)
print("\nComplex logic:")

def process_user(user: dict[str, str | int]) -> bool:
    """Process user with validation and side effects."""
    # Check required fields
    if not user.get("name"):
        print("Error: name required")
        return False
    
    # Validate
    name = user.get("name")
    if len(name) < 2:  # type: ignore
        print(f"Error: name too short: {name}")
        return False
    
    # Process
    print(f"Processing: {name}")
    return True

# ❌ Comprehension is hard to read here:
# results = [process_user(u) for u in users]

# ✓ Loop is clearer:
users = [
    {"name": "Alice"},
    {"name": "B"},
    {"name": "Charlie"},
]

results = []
for user in users:
    if process_user(user):
        results.append(user)


# ============================================================================
# CHECKPOINT 6: Generator Expressions — Memory Efficient
# ============================================================================
"""
GENERATOR EXPRESSION: Like list comprehension but lazy (memory efficient).

Syntax: (expression for item in collection)  # Note: () not []

Generators:
  ✓ Don't create whole list in memory
  ✓ Compute items on-demand
  ✓ Perfect for large datasets
  ✓ Can iterate once only

Use when:
  - Processing large files/datasets
  - Only need first few items
  - Memory usage is critical
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# List comprehension: creates whole list in memory
squares_list: list[int] = [x ** 2 for x in range(10)]
print(f"List: {squares_list}")

# Generator expression: computes on-demand
squares_gen = (x ** 2 for x in range(10))
print(f"Generator: {squares_gen}")

# Iterate generator (can only iterate once!)
print("Iterating generator:")
for sq in squares_gen:
    print(sq, end=" ")

print("\n")

# Another iteration on same generator (empty!)
print("Second iteration (empty):")
for sq in squares_gen:
    print(sq, end=" ")  # Nothing prints!

# Practical: Process large file
def large_dataset():
    """Simulate reading large file."""
    for i in range(1_000_000):
        yield i

# Generator: memory efficient
numbers_gen = (x * 2 for x in large_dataset())  # Doesn't load all in memory
first_five = list(next(numbers_gen) for _ in range(5))
print(f"\n\nFirst 5 from large dataset: {first_five}")


# ============================================================================
# CHECKPOINT 7: Production Context — Comprehensions in Real Code
# ============================================================================
"""
In production, comprehensions are used for:

1. TRANSFORMING DATA FROM API/DATABASE:
   users_dicts = [{"id": 1, "name": "Alice"}, ...]
   user_ids = [u["id"] for u in users_dicts]

2. FILTERING RESULTS:
   active_users = [u for u in users if u.active]

3. BUILDING LOOKUP TABLES:
   user_by_id = {u.id: u for u in users}

4. EXTRACTING & TRANSFORMING:
   formatted = [f"{u.name} ({u.email})" for u in users]

5. BATCH PROCESSING WITH ERROR HANDLING:
   # Use loop, not comprehension, for complex error handling
   results = []
   for item in items:
       try:
           results.append(process(item))
       except ValueError:
           log.error(f"Failed: {item}")

6. CREATING RESPONSE MODELS:
   response = [UserResponse(**u.dict()) for u in users]

Best practices:
  ✓ Keep comprehensions simple and readable
  ✓ Use loops for complex logic or error handling
  ✓ Use generator expressions for large datasets
  ✓ Comment complex comprehensions
  ✓ Extract to separate function if too complex
"""

print("\n🚀 Production Patterns:")
print("  1. Use comprehensions for simple transformations")
print("  2. Use loops for complex logic or error handling")
print("  3. Use generator expressions for large datasets")
print("  4. Keep comprehensions readable (max 1-2 conditions)")
print("  5. Extract to function if comprehension is complex")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Create list comprehension: square all numbers 1-10
2. Filter only odd squares
3. Create dict: {number: square} for 1-5
4. Create set of unique lengths from words
5. Flatten nested list: [[1,2], [3,4], [5,6]]
6. Filter dict: keep only scores >= 80

Example outputs:
  Squares: [1, 4, 9, 16, ...]
  Odd squares: [1, 9, 25, ...]
  Dict: {1: 1, 2: 4, 3: 9, ...}
  Lengths: {5, 6}
  Flattened: [1, 2, 3, 4, 5, 6]
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
LIST COMPREHENSIONS:
  ✓ [expr for item in list] — simple transformation
  ✓ [expr for item in list if condition] — filter
  ✓ [expr for row in matrix for item in row] — flatten

DICT COMPREHENSIONS:
  ✓ {key: value for item in list}
  ✓ Perfect for building lookup tables
  ✓ Can invert key-value pairs

SET COMPREHENSIONS:
  ✓ {expr for item in list}
  ✓ Automatically removes duplicates

GENERATOR EXPRESSIONS:
  ✓ (expr for item in list) — lazy, memory efficient
  ✓ Use for large datasets

BEST PRACTICES:
  ✓ Keep comprehensions readable
  ✓ Use loops for complex logic
  ✓ Use generators for large data
  ✓ Comment confusing comprehensions
  ✓ Max 2 conditions per comprehension

Next lesson: Functions (defining and calling)
"""


# ============================================================================
# This block only runs when you execute: python 03_comprehensions.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 03_comprehensions.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 List Comprehensions:")
    numbers = [1, 2, 3, 4, 5]
    squared = [x ** 2 for x in numbers]
    evens = [x for x in numbers if x % 2 == 0]
    print(f"Squared: {squared}")
    print(f"Evens: {evens}")
    
    print("\n🔑 Dict Comprehension:")
    words = ["apple", "banana", "orange"]
    word_lengths = {w: len(w) for w in words}
    print(f"Word lengths: {word_lengths}")
    
    print("\n⚡ Set Comprehension:")
    unique_lengths = {len(w) for w in words}
    print(f"Unique lengths: {unique_lengths}")
    
    print("\n🔄 Generator Expression:")
    gen = (x * 2 for x in range(5))
    print(f"Generated: {list(gen)}")
    
    print("\n✅ Comprehensions Complete!")
