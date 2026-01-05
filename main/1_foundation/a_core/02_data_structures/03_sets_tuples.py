"""
Sets & Tuples - Foundation Lesson 3c
=====================================

Master Python's specialized data structures.

🎯 Learning Objectives:
  ✓ Understand sets (unordered, unique items)
  ✓ Use set operations (union, intersection, difference)
  ✓ Understand tuples (immutable ordered sequences)
  ✓ Use tuples as dict keys and function returns
  ✓ Compare mutability: lists, dicts vs. sets, tuples
  ✓ Apply type hints for sets and tuples
  ✓ Know when to use each data structure
  ✓ Handle errors with sets (KeyError doesn't apply, but iteration patterns differ)

⏱️ Time: 25 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-3 (Variables, Types, Lists, Dicts)
"""

# ============================================================================
# CHECKPOINT 1: Sets — Unordered, Unique Collections
# ============================================================================
"""
A SET is an UNORDERED collection of UNIQUE items.

Sets are:
  ✓ UNORDERED (no index access)
  ✓ UNIQUE (duplicates removed automatically)
  ✓ MUTABLE (can add/remove items)
  ✓ FAST lookups (optimized internally)
  ✓ Great for membership testing and deduplication

Type hints: set[int], set[str], set[frozenset[str]]

Use cases:
  - Remove duplicates from a list
  - Check if item is in a collection (fast!)
  - Set operations (union, intersection, difference)
  - Prevent duplicate processing
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Create sets
numbers: set[int] = {1, 2, 3, 4, 5}
fruits: set[str] = {"apple", "banana", "orange"}
empty: set[int] = set()  # Must use set(), not {} (that's a dict!)

# Duplicates removed automatically
duplicates = {1, 2, 2, 3, 3, 3}
print(f"Duplicates removed: {duplicates}")  # {1, 2, 3}

# Convert list to set (remove duplicates)
numbers_with_dups = [1, 2, 2, 3, 3, 3, 4]
unique: set[int] = set(numbers_with_dups)
print(f"Unique numbers: {unique}")

print(f"Fruits set: {fruits}")
print(f"Length: {len(fruits)}")


# ============================================================================
# CHECKPOINT 2: Set Operations (Union, Intersection, Difference)
# ============================================================================
"""
Sets support mathematical operations:

  set1 | set2       → Union (items in either set)
  set1 & set2       → Intersection (items in both)
  set1 - set2       → Difference (items in set1 but not set2)
  set1 ^ set2       → Symmetric difference (items in either but not both)

These are FAST and make certain algorithms much simpler!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

group_a: set[str] = {"Alice", "Bob", "Charlie"}
group_b: set[str] = {"Bob", "Dave", "Eve"}

# Union: combine both groups
all_people: set[str] = group_a | group_b
print(f"Union (all people): {all_people}")

# Intersection: people in both groups
both: set[str] = group_a & group_b
print(f"Intersection (in both): {both}")

# Difference: in group_a but not group_b
only_a: set[str] = group_a - group_b
print(f"Only in group_a: {only_a}")

# Symmetric difference: in either but not both
unique_to_each: set[str] = group_a ^ group_b
print(f"Unique to each: {unique_to_each}")

# Method alternatives
union_method = group_a.union(group_b)
intersection_method = group_a.intersection(group_b)
print(f"\nUsing methods: union={union_method}, intersection={intersection_method}")


# ============================================================================
# CHECKPOINT 3: Adding & Removing from Sets
# ============================================================================
"""
Set methods:

  set.add(item)              → Add single item
  set.update(iterable)       → Add multiple items
  set.remove(item)           → Remove item (error if missing)
  set.discard(item)          → Remove item if exists (no error)
  set.pop()                  → Remove and return arbitrary item
  set.clear()                → Remove all items
"""

# 🎮 TRY IT: Select and run with Shift+Enter

numbers: set[int] = {1, 2, 3}

# Add single
numbers.add(4)
print(f"After add(4): {numbers}")

# Add multiple
numbers.update([5, 6, 7])
print(f"After update([5, 6, 7]): {numbers}")

# Remove (error if missing)
try:
    numbers.remove(3)
    print(f"After remove(3): {numbers}")
except KeyError:
    print("Item not in set")

# Discard (no error if missing)
numbers.discard(999)  # No error
print(f"After discard(999): {numbers}")

# Pop (remove arbitrary item)
removed = numbers.pop()
print(f"Popped: {removed}, Remaining: {numbers}")


# ============================================================================
# CHECKPOINT 4: Membership Testing & Set Comparisons
# ============================================================================
"""
Sets are FAST for membership testing:

  item in set        → Check if item exists (very fast!)
  set1 <= set2       → Subset? (all items in set1 are in set2)
  set1 >= set2       → Superset? (set1 contains all of set2)
  set1 == set2       → Equal? (same items)
"""

# 🎮 TRY IT: Select and run with Shift+Enter

fruits: set[str] = {"apple", "banana", "orange"}

# Membership (FAST for large sets!)
if "apple" in fruits:
    print("We have apples")

if "grape" not in fruits:
    print("We don't have grapes")

# Subset/Superset comparisons
small_set = {"apple", "banana"}
large_set = {"apple", "banana", "orange"}

if small_set <= large_set:
    print("small_set is subset of large_set")

if large_set >= small_set:
    print("large_set is superset of small_set")

# Equality
set1 = {1, 2, 3}
set2 = {3, 2, 1}
if set1 == set2:
    print("Sets are equal (order doesn't matter)")


# ============================================================================
# CHECKPOINT 5: Tuples — Immutable Sequences
# ============================================================================
"""
A TUPLE is an ORDERED collection that is IMMUTABLE (cannot change).

Tuples are:
  ✓ ORDERED (have indices like lists)
  ✓ IMMUTABLE (cannot modify after creation)
  ✓ HASHABLE (can be dict keys, set items)
  ✓ LIGHTER WEIGHT (use less memory than lists)

Type hints: tuple[int, ...], tuple[str, int, float], tuple[()]

Use cases:
  - Return multiple values from functions
  - Use as dict keys
  - Protect data from accidental changes
  - Store in sets or as dict keys
  - Named constants
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Create tuples
point: tuple[int, int] = (10, 20)
person: tuple[str, int, str] = ("Alice", 30, "Engineer")
mixed: tuple[int, str, float] = (42, "hello", 3.14)
single: tuple[str, ...] = ("apple",)  # Note the comma!
empty: tuple[()] = ()

print(f"Point: {point}")
print(f"Person: {person}")
print(f"Length: {len(person)}")

# Access by index (like lists)
x = point[0]
y = point[1]
print(f"Coordinates: x={x}, y={y}")

# Unpacking (assign items to variables)
name, age, job = person
print(f"Unpacked: {name}, {age}, {job}")


# ============================================================================
# CHECKPOINT 6: Tuple Unpacking & Returning Multiple Values
# ============================================================================
"""
UNPACKING: Extract tuple items into variables

  a, b, c = (1, 2, 3)  → a=1, b=2, c=3
  a, *rest = (1, 2, 3, 4)  → a=1, rest=[2, 3, 4]
  a, b, *_ = (1, 2, 3, 4, 5)  → ignore extra values

Tuples are perfect for returning multiple values from functions!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Unpacking
coordinates: tuple[int, int, int] = (10, 20, 30)
x, y, z = coordinates
print(f"Unpacked: x={x}, y={y}, z={z}")

# Unpacking with rest
data: tuple[int, ...] = (1, 2, 3, 4, 5)
first, *rest = data
print(f"First: {first}, Rest: {rest}")

# Swap values (Python magic!)
a, b = 10, 20
a, b = b, a
print(f"Swapped: a={a}, b={b}")

# Function returning multiple values
def get_user() -> tuple[str, int, str]:
    """Return user info as tuple."""
    return ("Alice", 30, "Engineer")

name, age, job = get_user()
print(f"\nReturned multiple values: {name}, {age}, {job}")

# Dictionary iteration returns tuples
person_dict = {"name": "Bob", "age": 25}
for key, value in person_dict.items():  # .items() returns tuples
    print(f"  {key}: {value}")


# ============================================================================
# CHECKPOINT 7: Tuples as Dict Keys & in Sets
# ============================================================================
"""
Because tuples are IMMUTABLE & HASHABLE, they can be:
  1. Dictionary keys
  2. Set items

Lists and dicts CANNOT be dict keys or in sets (they're mutable).

This makes tuples perfect for:
  - Geographic coordinates as dict keys
  - Time slots as set items
  - Composite keys for databases
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Tuples as dict keys
location_population: dict[tuple[int, int], int] = {
    (40, -74): 8_300_000,  # New York coordinates
    (34, -118): 3_900_000,  # Los Angeles coordinates
    (41, -87): 2_700_000,   # Chicago coordinates
}

nyc_pop = location_population[(40, -74)]
print(f"NYC population: {nyc_pop}")

# Tuples in sets
visited_cities: set[tuple[str, str]] = {
    ("New York", "USA"),
    ("London", "UK"),
    ("Paris", "France"),
}

if ("New York", "USA") in visited_cities:
    print("We've visited New York!")

# Cannot use lists as dict keys!
# ❌ WRONG: coord_bad = {[10, 20]: "position"}  # TypeError: unhashable type: 'list'

# But tuples work:
# ✓ RIGHT:
coord_good = {(10, 20): "position"}
print(f"\nCoordinate as key: {coord_good}")


# ============================================================================
# CHECKPOINT 8: Production Context — Choosing Data Structures
# ============================================================================
"""
When to use each data structure:

LIST [item1, item2]:
  ✓ Need ordered items
  ✓ Need to modify (add/remove)
  ✓ Use: list[str], list[dict[str, int]]
  ✗ Don't use as dict key or in sets

TUPLE (item1, item2):
  ✓ Need immutable sequence (read-only)
  ✓ Return multiple values from functions
  ✓ Use as dict keys or in sets
  ✓ Use: tuple[str, int], tuple[int, ...]
  ✗ Cannot modify after creation

DICT {key: value}:
  ✓ Need key-value lookup
  ✓ Structure complex data
  ✓ Use: dict[str, int], dict[str, list[int]]
  ✗ Can't use as dict key (mutable)

SET {item1, item2}:
  ✓ Need unique items
  ✓ Need fast membership testing
  ✓ Need set operations (union, intersection)
  ✓ Use: set[str], set[int]
  ✗ Unordered (no index access)

IN FASTAPI / PYDANTIC:
  - Pydantic models convert JSON dicts to typed objects
  - Function returns often use list[Model] or dict[str, Model]
  - URLs use tuples for routing: ("/users/{id}", ["GET"])
  - Configuration uses dicts
  - Results often use sets for fast lookups
"""

print("\n🚀 Data Structure Choice Guide:")
print("  - Need ordered & mutable? → list[type]")
print("  - Need ordered & immutable? → tuple[types, ...]")
print("  - Need key-value pairs? → dict[key_type, value_type]")
print("  - Need unique items & fast membership? → set[type]")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Create a set of your 5 favorite numbers
2. Create another set of 5 random numbers
3. Find common numbers (intersection)
4. Find numbers only in first set (difference)
5. Add a new number to the first set
6. Create a tuple of (name, age, city) for a person
7. Unpack it into three variables
8. Create a dict with tuple keys: {(1, 2): "point", (3, 4): "point"}
9. Use a tuple as a set item

Example:
  favorites = {1, 2, 3, 4, 5}
  random_nums = {3, 4, 6, 7, 8}
  common = favorites & random_nums
  etc.
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
SETS:
  ✓ Unordered, unique collections
  ✓ Use type hints: set[int], set[str]
  ✓ Fast membership testing (key in set)
  ✓ Set operations: union |, intersection &, difference -
  ✓ Methods: add(), update(), remove(), discard(), clear()
  ✓ Cannot be dict keys (mutable)

TUPLES:
  ✓ Ordered, immutable sequences
  ✓ Use type hints: tuple[int, str, float], tuple[int, ...]
  ✓ Return multiple values from functions
  ✓ Can be dict keys and in sets (immutable!)
  ✓ Unpack: a, b, c = (1, 2, 3)
  ✓ Cannot modify after creation

CHOOSING DATA STRUCTURES:
  ✓ list: ordered, mutable
  ✓ tuple: ordered, immutable
  ✓ dict: key-value, fast lookup
  ✓ set: unique, fast membership, math operations

Next lesson: Control Flow (if, for, while)
"""


# ============================================================================
# This block only runs when you execute: python 03_sets_tuples.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 03_sets_tuples.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 Sets: Unique Collections")
    numbers = {1, 2, 2, 3, 3, 3}
    print(f"Set from duplicates: {numbers}")
    
    print("\n🔄 Set Operations:")
    a = {1, 2, 3}
    b = {2, 3, 4}
    print(f"Union: {a | b}")
    print(f"Intersection: {a & b}")
    print(f"Difference: {a - b}")
    
    print("\n🔒 Tuples: Immutable Sequences")
    point = (10, 20)
    x, y = point
    print(f"Point: {point}, Unpacked: x={x}, y={y}")
    
    print("\n🔑 Tuples as Dict Keys:")
    coords = {(10, 20): "origin", (30, 40): "point"}
    print(f"Location data: {coords}")
    
    print("\n✅ When to Use Each:")
    print("  - List: ordered, mutable")
    print("  - Tuple: ordered, immutable, can be key")
    print("  - Dict: key-value pairs")
    print("  - Set: unique items, fast lookup")
