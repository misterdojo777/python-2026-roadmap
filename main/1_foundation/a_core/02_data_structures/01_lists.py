"""
Lists - Foundation Lesson 3a
=============================

Master Python's most versatile data structure.

🎯 Learning Objectives:
  ✓ Create and index lists
  ✓ Slice lists and understand negative indexing
  ✓ Modify lists (append, extend, insert, remove, pop)
  ✓ Learn common list methods and properties
  ✓ Handle errors gracefully (IndexError, ValueError)
  ✓ Use type hints with lists (list[type])
  ✓ Understand mutability and list copying

⏱️ Time: 25 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-2 (Variables, Types, Type Hints)
"""

# ============================================================================
# CHECKPOINT 1: Creating Lists & Type Hints
# ============================================================================
"""
A list is an ORDERED collection of items. Use [] to create lists.

Lists are:
  ✓ MUTABLE (can change items)
  ✓ ORDERED (items have positions)
  ✓ FLEXIBLE (can mix types, though not recommended)

Type hints for lists: list[int], list[str], list[dict[str, int]], etc.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Create lists with type hints
numbers: list[int] = [1, 2, 3, 4, 5]
fruits: list[str] = ["apple", "banana", "orange"]
mixed: list[int | str] = [1, "hello", 2, "world"]  # Multiple types
empty: list[int] = []  # Empty list

# Nested lists (list of lists)
matrix: list[list[int]] = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

print(f"Numbers: {numbers}")
print(f"Fruits: {fruits}")
print(f"Matrix:\n{matrix}")
print(f"Empty list: {empty}")
print(f"Length of numbers: {len(numbers)}")


# ============================================================================
# CHECKPOINT 2: Indexing with Positive & Negative Indices
# ============================================================================
"""
Access individual list items by position (index).

Positive indexing: 0-based, left to right
  index:  0    1      2        3
  list: ["apple", "banana", "orange", "grape"]

Negative indexing: -1 is last, -2 is second-to-last, etc.
  index: -4      -3      -2       -1
  list: ["apple", "banana", "orange", "grape"]
"""

# 🎮 TRY IT: Select and run with Shift+Enter

fruits: list[str] = ["apple", "banana", "orange", "grape"]

# Positive indexing
first: str = fruits[0]    # "apple"
second: str = fruits[1]   # "banana"
third: str = fruits[2]    # "orange"

print(f"First fruit: {first}")
print(f"Second fruit: {second}")
print(f"Third fruit: {third}")

# Negative indexing
last: str = fruits[-1]      # "grape" (last item)
second_last: str = fruits[-2]  # "orange"

print(f"\nLast fruit: {last}")
print(f"Second-to-last: {second_last}")

# What happens with out-of-bounds index?
# 🎮 UNCOMMENT to see the error:
# try:
#     bad = fruits[10]
# except IndexError as e:
#     print(f"Error: {e}")  # list index out of range


# ============================================================================
# CHECKPOINT 3: Slicing & The Slice Notation
# ============================================================================
"""
Extract multiple items at once with SLICING.

Syntax: list[start:stop:step]
  start: where to begin (default 0)
  stop: where to end EXCLUSIVE (default end of list)
  step: interval (default 1)

Examples:
  numbers[0:3]   → [0, 1, 2]       (items at index 0, 1, 2)
  numbers[::2]   → [0, 2, 4, 6]    (every 2nd item)
  numbers[::-1]  → [9, 8, 7, ...]  (reversed!)
"""

# 🎮 TRY IT: Select and run with Shift+Enter

numbers: list[int] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Basic slices
first_three: list[int] = numbers[0:3]  # [0, 1, 2]
middle: list[int] = numbers[3:7]  # [3, 4, 5, 6]
last_three: list[int] = numbers[-3:]  # [7, 8, 9]

print(f"First 3: {first_three}")
print(f"Middle (3:7): {middle}")
print(f"Last 3: {last_three}")

# Step
every_other: list[int] = numbers[::2]  # [0, 2, 4, 6, 8]
every_third: list[int] = numbers[::3]  # [0, 3, 6, 9]

print(f"Every other: {every_other}")
print(f"Every third: {every_third}")

# Reverse!
reversed_list: list[int] = numbers[::-1]  # [9, 8, 7, ...]
print(f"Reversed: {reversed_list}")

# Slices create COPIES (not references)
original: list[int] = [1, 2, 3]
copy: list[int] = original[:]  # Creates a new list
copy[0] = 999
print(f"\nOriginal: {original}, Copy: {copy}")  # Original unchanged


# ============================================================================
# CHECKPOINT 4: Modifying Lists (Mutation)
# ============================================================================
"""
Lists are MUTABLE—you can change them!

Common methods:
  list.append(item)          → Add to end
  list.extend(iterable)      → Add multiple items from another list
  list.insert(index, item)   → Insert at specific position
  list.remove(item)          → Remove first occurrence of item
  list.pop(index)            → Remove and return item at index
  list.clear()               → Remove all items
  list.sort()                → Sort in-place
  list.reverse()             → Reverse in-place
"""

# 🎮 TRY IT: Select and run with Shift+Enter

numbers: list[int] = [1, 2, 3]

# append - add single item
numbers.append(4)
print(f"After append(4): {numbers}")  # [1, 2, 3, 4]

# extend - add multiple items
numbers.extend([5, 6, 7])
print(f"After extend([5, 6, 7]): {numbers}")  # [1, 2, 3, 4, 5, 6, 7]

# insert - add at specific position
numbers.insert(0, 0)  # Insert 0 at position 0
print(f"After insert(0, 0): {numbers}")  # [0, 1, 2, 3, 4, 5, 6, 7]

# remove - remove first occurrence
numbers.remove(3)  # Removes first 3 it finds
print(f"After remove(3): {numbers}")  # [0, 1, 2, 4, 5, 6, 7]

# pop - remove and return
popped: int = numbers.pop()  # Remove last item
print(f"Popped: {popped}, Remaining: {numbers}")

# pop with index
popped_first: int = numbers.pop(0)  # Remove first item
print(f"Popped first: {popped_first}, Remaining: {numbers}")

# Clear (remove all)
temp = [1, 2, 3]
temp.clear()
print(f"After clear(): {temp}")  # []


# ============================================================================
# CHECKPOINT 5: Error Handling with Lists
# ============================================================================
"""
Two common errors when working with lists:

1. IndexError: Trying to access index that doesn't exist
   numbers[999]  → IndexError: list index out of range

2. ValueError: Item not in list (when using remove)
   list.remove(item_not_in_list)  → ValueError: item not in list

Use try/except to handle these gracefully (Lesson 06 covers this).
"""

# 🎮 TRY IT: Select and run with Shift+Enter

numbers: list[int] = [10, 20, 30]

# Safe access with try/except
def safe_get(lst: list[int], index: int) -> int | None:
    """Get item at index, return None if out of bounds."""
    try:
        return lst[index]
    except IndexError:
        print(f"Index {index} is out of range")
        return None

result = safe_get(numbers, 1)  # Works: 20
print(f"Safe access [1]: {result}")

result = safe_get(numbers, 999)  # Doesn't crash
print(f"Safe access [999]: {result}")

# Safe remove
def safe_remove(lst: list[int], item: int) -> bool:
    """Remove item if it exists, return success."""
    try:
        lst.remove(item)
        return True
    except ValueError:
        print(f"Item {item} not found in list")
        return False

success = safe_remove(numbers, 20)  # Works
print(f"Removed 20: {success}, List: {numbers}")

success = safe_remove(numbers, 999)  # Doesn't crash
print(f"Removed 999: {success}, List: {numbers}")


# ============================================================================
# CHECKPOINT 6: Iteration & List Comprehension
# ============================================================================
"""
Iterate over lists with for loops.

For loops can:
  1. Loop through items: for item in list
  2. Loop with index: for i, item in enumerate(list)
  3. Create new lists: list comprehension [expression for item in list]
"""

# 🎮 TRY IT: Select and run with Shift+Enter

numbers: list[int] = [1, 2, 3, 4, 5]

# Basic iteration
print("Numbers:")
for num in numbers:
    print(f"  {num}")

# Iteration with index
print("\nWith index:")
for i, num in enumerate(numbers):
    print(f"  Index {i}: {num}")

# List comprehension (create new list by transforming)
squared: list[int] = [x ** 2 for x in numbers]
print(f"\nSquared: {squared}")  # [1, 4, 9, 16, 25]

# List comprehension with filter
evens: list[int] = [x for x in numbers if x % 2 == 0]
print(f"Even numbers: {evens}")  # [2, 4]

# More complex
doubled_evens: list[int] = [x * 2 for x in numbers if x % 2 == 0]
print(f"Doubled evens: {doubled_evens}")  # [4, 8]


# ============================================================================
# CHECKPOINT 7: List Copying & Mutability
# ============================================================================
"""
Important: Assignment creates a REFERENCE, not a copy!

  my_list = [1, 2, 3]
  my_copy = my_list      # ❌ WRONG: my_copy points to same list!
  my_copy[0] = 999
  print(my_list)         # [999, 2, 3] — original changed!

To copy, use:
  my_copy = my_list[:]   # ✓ Shallow copy
  my_copy = my_list.copy()  # ✓ Shallow copy
  my_copy = list(my_list)    # ✓ Shallow copy
"""

# 🎮 TRY IT: Select and run with Shift+Enter

original: list[int] = [1, 2, 3]

# ❌ WRONG: Assignment = reference, not copy
reference = original
reference[0] = 999
print(f"Original: {original}")  # [999, 2, 3] — CHANGED!

# ✓ RIGHT: Use slice or .copy()
original = [1, 2, 3]
copy_slice = original[:]
copy_slice[0] = 999
print(f"Original: {original}, Copy: {copy_slice}")  # Original unchanged!

# ✓ RIGHT: Use .copy()
original = [1, 2, 3]
copy_method = original.copy()
copy_method[0] = 999
print(f"Original: {original}, Copy: {copy_method}")  # Original unchanged!


# ============================================================================
# CHECKPOINT 8: Production Context — Lists in Real Code
# ============================================================================
"""
In real applications, you'll use lists for:
  1. Collecting user inputs or API responses
  2. Processing batches of data
  3. Building datasets for machine learning
  4. Storing database rows as dicts

In FastAPI + Pydantic, you'll use:
  - list[UserModel] — list of Pydantic models
  - list[dict[str, str]] — list of dictionaries
  - Type hints are CRUCIAL for validation!

Example:
  from fastapi import FastAPI
  from pydantic import BaseModel
  
  class User(BaseModel):
      id: int
      name: str
  
  @app.get("/users")
  async def get_users() -> list[User]:
      return [User(id=1, name="Alice"), User(id=2, name="Bob")]

Type hints on list return values enable FastAPI to:
  1. Validate the response structure
  2. Generate API documentation
  3. Serialize to JSON correctly
"""

print("\n🚀 Lists in Production:")
print("  - FastAPI uses list[Model] type hints")
print("  - Pydantic validates list items against Model")
print("  - Type hints on lists enable API documentation")
print("  - Always use type hints for lists in production code")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Create a list of your 5 favorite foods (type hint: list[str])
2. Access the first and last item
3. Add a new food with append()
4. Remove your least favorite using remove()
5. Get every other food using slicing
6. Create a list of foods in REVERSE
7. Create a new list with food names in UPPERCASE using comprehension

Example:
  foods = ["pizza", "sushi", "tacos", "pasta", "burger"]
  # Access first: foods[0] → "pizza"
  # Access last: foods[-1] → "burger"
  # etc.
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
✓ Lists are ordered, mutable collections
✓ Use type hints: list[int], list[str], list[dict[str, int]], etc.
✓ Index with [0], [-1], or slice with [start:stop:step]
✓ Negative indices count from the end: [-1] is last item
✓ Slicing creates a NEW list (doesn't modify original)
✓ Methods: append(), extend(), insert(), remove(), pop(), clear()
✓ Use try/except for IndexError and ValueError
✓ Assignment (a = b) creates reference; use .copy() or [:] for true copy
✓ List comprehension [x for x in lst] is powerful for transforming lists
✓ In FastAPI, use list[Model] type hints for API responses

Next lesson: Dictionaries (key-value pairs)
"""


# ============================================================================
# This block only runs when you execute: python 01_lists.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 01_lists.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 List Creation & Type Hints:")
    numbers: list[int] = [1, 2, 3, 4, 5]
    print(f"Numbers: {numbers}")
    
    print("\n🔍 Indexing & Slicing:")
    print(f"First: {numbers[0]}, Last: {numbers[-1]}")
    print(f"First 3: {numbers[:3]}, Last 2: {numbers[-2:]}")
    print(f"Reversed: {numbers[::-1]}")
    
    print("\n✏️  Modifying Lists:")
    my_list = [10, 20, 30]
    my_list.append(40)
    my_list.extend([50, 60])
    print(f"After append & extend: {my_list}")
    
    print("\n🔄 List Comprehension:")
    squared = [x ** 2 for x in numbers]
    print(f"Squared: {squared}")
    
    print("\n✅ List Immutability (Copying):")
    original = [1, 2, 3]
    copy = original.copy()
    copy[0] = 999
    print(f"Original: {original}, Copy: {copy}")
