"""
Dictionaries - Foundation Lesson 3b
====================================

Master Python's key-value pair data structure.

🎯 Learning Objectives:
  ✓ Create and access dictionaries
  ✓ Understand key-value relationships
  ✓ Add, modify, and delete items
  ✓ Use common dict methods (keys, values, items, get, pop)
  ✓ Handle errors gracefully (KeyError)
  ✓ Use type hints with dicts (dict[str, int])
  ✓ Iterate over dictionaries efficiently
  ✓ Understand mutability and dict copying

⏱️ Time: 25 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-3 (Variables, Types, Lists)
"""

# ============================================================================
# CHECKPOINT 1: Creating Dictionaries & Type Hints
# ============================================================================
"""
A dictionary is an UNORDERED collection of KEY-VALUE PAIRS.

Dictionaries are:
  ✓ MUTABLE (can change values)
  ✓ KEY-BASED access (not by index)
  ✓ Fast lookups (optimized internally)
  ✓ Perfect for structured data

Type hints: dict[KeyType, ValueType]
  dict[str, int]       → Keys are strings, values are integers
  dict[str, list[int]] → Keys are strings, values are lists of integers
  dict[str, str]       → Both keys and values are strings
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Create dictionaries with type hints
person: dict[str, str] = {
    "name": "Alice",
    "city": "New York",
    "job": "Engineer",
}

config: dict[str, int] = {
    "max_connections": 100,
    "timeout": 30,
    "retry_count": 3,
}

# Mixed value types (less common, but valid)
data: dict[str, str | int | float] = {
    "name": "Bob",
    "age": 30,
    "height": 5.9,
}

# Empty dictionary
empty: dict[str, str] = {}

print(f"Person: {person}")
print(f"Config: {config}")
print(f"Data: {data}")
print(f"Length: {len(person)}")


# ============================================================================
# CHECKPOINT 2: Accessing Values with Keys
# ============================================================================
"""
Access dictionary values using their keys.

Two ways:
  1. dict[key]      → Returns value or raises KeyError if key missing
  2. dict.get(key)  → Returns value or None if key missing (SAFER)
  3. dict.get(key, default)  → Returns default if key missing

Use .get() in production code to avoid crashes!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

person: dict[str, str] = {
    "name": "Alice",
    "city": "New York",
    "job": "Engineer",
}

# Direct access with []
name: str = person["name"]
print(f"Name: {name}")  # "Alice"

# Safe access with .get()
job: str | None = person.get("job")  # Works: "Engineer"
print(f"Job: {job}")

salary: str | None = person.get("salary")  # Missing key
print(f"Salary: {salary}")  # None (no error!)

# .get() with default value
salary_safe: str = person.get("salary", "Not specified")
print(f"Salary with default: {salary_safe}")  # "Not specified"

# What happens with direct access of missing key?
# 🎮 UNCOMMENT to see the error:
# try:
#     bad = person["salary"]
# except KeyError as e:
#     print(f"Error: {e}")


# ============================================================================
# CHECKPOINT 3: Modifying Dictionaries
# ============================================================================
"""
Dictionaries are mutable—change them with:

  dict[key] = value      → Set/update a key-value pair
  dict.update(other)     → Merge another dict
  del dict[key]          → Delete a key-value pair
  dict.pop(key)          → Remove and return value
  dict.clear()           → Remove all items
"""

# 🎮 TRY IT: Select and run with Shift+Enter

person: dict[str, str] = {"name": "Alice", "city": "New York"}

# Add/update
person["age"] = "30"
print(f"After adding age: {person}")

person["city"] = "Boston"  # Update existing
print(f"After updating city: {person}")

# Update multiple at once
person.update({"job": "Engineer", "salary": "100k"})
print(f"After update(): {person}")

# Delete with del
del person["salary"]
print(f"After del salary: {person}")

# Pop: remove and return
job: str = person.pop("job")  # Remove and return "Engineer"
print(f"Popped job: {job}, Remaining: {person}")

# Pop with default (if key missing)
unknown = person.pop("unknown", "N/A")
print(f"Popped unknown: {unknown}")

# Clear all
temp = {"a": 1, "b": 2}
temp.clear()
print(f"After clear(): {temp}")  # {}


# ============================================================================
# CHECKPOINT 4: Error Handling with Dictionaries
# ============================================================================
"""
Two common errors with dictionaries:

1. KeyError: Accessing a key that doesn't exist
   config["missing"]  → KeyError: 'missing'

2. ValueError: Invalid value format
   int(user_input)  → ValueError if input isn't numeric

Use try/except or .get() to handle gracefully.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

config: dict[str, str] = {
    "host": "localhost",
    "port": "5432",
    "database": "mydb",
}

# Safe access pattern
def get_config(key: str, default: str = "unknown") -> str:
    """Get config value safely."""
    return config.get(key, default)

print(f"Host: {get_config('host')}")
print(f"Timeout: {get_config('timeout', 'default timeout')}")

# Safe type conversion
def get_int_config(key: str, default: int = 0) -> int:
    """Get config value as integer."""
    try:
        value = config.get(key, str(default))
        return int(value)
    except ValueError:
        print(f"Could not convert {key} to integer")
        return default

port = get_int_config("port")
print(f"Port (as int): {port}")  # 5432

timeout = get_int_config("timeout", 30)
print(f"Timeout (as int): {timeout}")  # 30 (default)


# ============================================================================
# CHECKPOINT 5: Iterating Over Dictionaries
# ============================================================================
"""
Three ways to iterate:

  for key in dict:            → Iterate over keys
  for value in dict.values(): → Iterate over values
  for key, value in dict.items():  → Iterate over key-value pairs (BEST)
"""

# 🎮 TRY IT: Select and run with Shift+Enter

person: dict[str, str] = {
    "name": "Alice",
    "city": "New York",
    "job": "Engineer",
}

# Iterate keys only
print("Keys:")
for key in person:
    print(f"  {key}")

# Iterate values only
print("\nValues:")
for value in person.values():
    print(f"  {value}")

# Iterate key-value pairs (BEST!)
print("\nKey-Value Pairs:")
for key, value in person.items():
    print(f"  {key}: {value}")

# Build new dict from iteration
uppercase: dict[str, str] = {k: v.upper() for k, v in person.items()}
print(f"\nUppercase values: {uppercase}")


# ============================================================================
# CHECKPOINT 6: Dictionary Methods & Properties
# ============================================================================
"""
Common dict methods:

  len(dict)           → Number of key-value pairs
  key in dict         → Check if key exists (fast!)
  dict.keys()         → All keys (dict_keys object)
  dict.values()       → All values (dict_values object)
  dict.items()        → All key-value pairs (dict_items object)
  dict.setdefault(k, v) → Get value or set if missing
"""

# 🎮 TRY IT: Select and run with Shift+Enter

config: dict[str, int] = {
    "workers": 4,
    "timeout": 30,
    "retries": 3,
}

# Length
print(f"Config items: {len(config)}")  # 3

# Check if key exists
if "workers" in config:
    print(f"Workers configured: {config['workers']}")

if "debug" not in config:
    print("Debug mode not configured")

# Keys, values
print(f"Keys: {list(config.keys())}")  # Convert to list for printing
print(f"Values: {list(config.values())}")

# setdefault: get or set
workers = config.setdefault("workers", 2)  # Key exists, returns 4
print(f"Workers: {workers}")

debug = config.setdefault("debug", False)  # Key missing, sets to False
print(f"Debug: {debug}, Config: {config}")


# ============================================================================
# CHECKPOINT 7: Dictionary Copying & Nested Dicts
# ============================================================================
"""
Like lists, assignment creates a REFERENCE, not a copy!

  original = {"name": "Alice"}
  copy = original  # ❌ WRONG: points to same dict

Use .copy() for shallow copy:
  copy = original.copy()  # ✓ RIGHT

NESTED DICTIONARIES: Dicts containing other dicts
  data = {"user": {"name": "Alice"}, "age": 30}
  data["user"]["name"]  → "Alice"
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Assignment = reference
original: dict[str, str] = {"name": "Alice"}
reference = original
reference["name"] = "Bob"
print(f"Original: {original}")  # {"name": "Bob"} — CHANGED!

# Shallow copy is correct
original = {"name": "Alice", "city": "New York"}
copy = original.copy()
copy["name"] = "Bob"
print(f"Original: {original}, Copy: {copy}")  # Original unchanged

# Nested dictionaries
user: dict[str, str | dict[str, str]] = {
    "name": "Alice",
    "address": {
        "street": "123 Main St",
        "city": "New York",
    },
}

# Access nested values
city: str = user["address"]["city"]  # type: ignore
print(f"\nCity: {city}")

# Modify nested
user["address"]["city"] = "Boston"  # type: ignore
print(f"Updated address: {user}")


# ============================================================================
# CHECKPOINT 8: Production Context — Dicts in Real Code
# ============================================================================
"""
In production code, you'll use dictionaries for:

1. CONFIGURATION:
   config = {"host": "localhost", "port": 5432}

2. API RESPONSES:
   response: dict[str, str | int] = {
       "status": "success",
       "user_id": 123,
   }

3. PYDANTIC MODELS:
   Pydantic converts dicts to type-safe objects:
   
   from pydantic import BaseModel
   
   class User(BaseModel):
       name: str
       age: int
   
   # Pydantic converts dict to User model:
   user_data = {"name": "Alice", "age": 30}
   user = User(**user_data)

4. DATABASE RESULTS:
   # SQLAlchemy returns row dicts:
   rows: list[dict[str, str | int]] = db.query(User).all()

In FastAPI:
  - Request bodies are dicts (parsed from JSON)
  - Response bodies are dicts (serialized to JSON)
  - Pydantic models provide type safety on top

Type hints on dict parameters/returns enable:
  - Pydantic validation
  - API documentation generation
  - IDE autocomplete
"""

print("\n🚀 Dicts in Production:")
print("  - Store configuration data")
print("  - Represent API responses (before Pydantic validation)")
print("  - Build datasets from databases")
print("  - Always use type hints: dict[str, int], etc.")
print("  - Use .get() for safe access in production")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
Create a student record (dict) with:
  - name (str)
  - age (int)
  - courses (list of course names)
  - grades (dict of course -> grade)

Example:
  student: dict[str, str | int | list | dict] = {
      "name": "Alice",
      "age": 20,
      "courses": ["Math", "Physics", "Chemistry"],
      "grades": {"Math": "A", "Physics": "B", "Chemistry": "A"},
  }

Then:
  1. Print the student's name
  2. Add a new course
  3. Update a grade
  4. List all courses
  5. Print all grades using .items()
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
✓ Dicts are key-value pairs, accessed by key (not index)
✓ Use type hints: dict[str, int], dict[str, list[str]], etc.
✓ Access with dict[key] or safer dict.get(key, default)
✓ Modify with dict[key] = value, dict.update(), del dict[key]
✓ .get() is safer than [] for production code
✓ Use .items() to iterate key-value pairs together
✓ Check key existence with: if key in dict
✓ Assignment (a = b) creates reference; use .copy() for true copy
✓ Nested dicts for complex structured data
✓ Pydantic converts dicts to type-safe models in FastAPI

Next lesson: Sets & Tuples
"""


# ============================================================================
# This block only runs when you execute: python 02_dictionaries.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 02_dictionaries.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 Dictionary Creation & Access:")
    person: dict[str, str] = {"name": "Alice", "city": "New York"}
    print(f"Person: {person}")
    print(f"Name: {person['name']}")
    print(f"Job (safe): {person.get('job', 'Unknown')}")
    
    print("\n✏️  Modifying Dictionaries:")
    person["job"] = "Engineer"
    person.update({"age": "30"})
    print(f"Updated: {person}")
    
    print("\n🔄 Iterating:")
    for key, value in person.items():
        print(f"  {key}: {value}")
    
    print("\n📦 Nested Dictionaries:")
    user: dict[str, str | dict[str, str]] = {
        "name": "Bob",
        "address": {"city": "Boston", "zip": "02101"},
    }
    print(f"User city: {user['address']['city']}")  # type: ignore
