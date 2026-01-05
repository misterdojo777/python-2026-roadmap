"""
Loops - Foundation Lesson 4b
=============================

Master iteration with for and while loops.

🎯 Learning Objectives:
  ✓ Understand for loops (iterating over collections)
  ✓ Use range() for numeric iteration
  ✓ Understand enumerate() for index + value
  ✓ Understand zip() for parallel iteration
  ✓ Use while loops and break/continue/else
  ✓ Understand loop control flow
  ✓ Handle errors in loops gracefully
  ✓ Apply loops in production patterns

⏱️ Time: 25 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-4 (Variables, Types, Data Structures, Conditionals)
"""

# ============================================================================
# CHECKPOINT 1: For Loops — Iterating Over Collections
# ============================================================================
"""
FOR LOOP: Iterate over items in a collection.

  for item in collection:
      # Do something with item

Collections: list, tuple, dict, set, string, range

Python does the looping for you—you get each item in order.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# For loop over list
fruits: list[str] = ["apple", "banana", "orange"]

for fruit in fruits:
    print(f"I like {fruit}")

# For loop over string (iterates characters)
word: str = "hello"
for char in word:
    print(char)

# For loop over dict (iterates keys)
person: dict[str, str] = {"name": "Alice", "city": "New York"}

for key in person:
    print(f"Key: {key}, Value: {person[key]}")

# For loop over tuple
point: tuple[int, int, int] = (10, 20, 30)

for coord in point:
    print(coord)


# ============================================================================
# CHECKPOINT 2: range() — Numeric Iteration
# ============================================================================
"""
range() generates a sequence of numbers for looping:

  range(stop)         → 0, 1, 2, ..., stop-1
  range(start, stop)  → start, start+1, ..., stop-1
  range(start, stop, step) → start, ..., step-sized jumps

Common uses:
  range(5)      → [0, 1, 2, 3, 4]
  range(1, 6)   → [1, 2, 3, 4, 5]
  range(0, 10, 2) → [0, 2, 4, 6, 8]
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# range(stop)
print("0 to 4:")
for i in range(5):
    print(i, end=" ")

# range(start, stop)
print("\n\n1 to 5:")
for i in range(1, 6):
    print(i, end=" ")

# range with step
print("\n\nEvery 2nd from 0 to 10:")
for i in range(0, 10, 2):
    print(i, end=" ")

# Negative step (reverse)
print("\n\nReverse 5 to 1:")
for i in range(5, 0, -1):
    print(i, end=" ")

# Practical: Count from 1 to 3
print("\n\nPractical use (count 1-3):")
for i in range(1, 4):
    print(f"Iteration {i}")


# ============================================================================
# CHECKPOINT 3: enumerate() — Index + Value
# ============================================================================
"""
enumerate() gives you BOTH the index AND value while looping:

  for index, value in enumerate(collection):
      # index = 0, 1, 2, ...
      # value = item at that index

Very useful when you need position information!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

fruits: list[str] = ["apple", "banana", "orange", "grape"]

# With enumerate
for i, fruit in enumerate(fruits):
    print(f"Index {i}: {fruit}")

# With custom start index
print("\nWith start=1:")
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")

# Practical use: process items with position awareness
print("\nFinding item:")
search_for = "banana"
for i, fruit in enumerate(fruits):
    if fruit == search_for:
        print(f"Found '{search_for}' at index {i}")
        break


# ============================================================================
# CHECKPOINT 4: zip() — Parallel Iteration
# ============================================================================
"""
zip() combines multiple collections for parallel iteration:

  for item1, item2, item3 in zip(list1, list2, list3):
      # Process items from all lists together

Perfect for pairing related items!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

names: list[str] = ["Alice", "Bob", "Charlie"]
ages: list[int] = [30, 25, 35]

# Zip together
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

# Practical: Combine lists into list of tuples
pairs: list[tuple[str, int]] = list(zip(names, ages))
print(f"\nPairs: {pairs}")

# zip stops at shortest list
names2 = ["Alice", "Bob"]
ages2 = [30, 25, 35, 40]  # Longer

for name, age in zip(names2, ages2):
    print(f"{name}: {age}")  # Only 2 iterations (shortest)


# ============================================================================
# CHECKPOINT 5: While Loops & Control Flow
# ============================================================================
"""
WHILE LOOP: Repeat as long as condition is True.

  while condition:
      # Runs repeatedly while condition is True

Control statements:
  break    → Exit loop immediately
  continue → Skip to next iteration
  else     → Runs if loop completes (no break)
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Basic while loop
count: int = 0
print("While loop (count 1-3):")
while count < 3:
    count += 1
    print(count)

# While with break
print("\nWhile with break:")
i = 0
while i < 10:
    if i == 3:
        print("Breaking at 3")
        break
    print(i)
    i += 1

# While with continue
print("\nWhile with continue (skip 2):")
i = 0
while i < 5:
    i += 1
    if i == 2:
        continue  # Skip this iteration
    print(i)

# While with else
print("\nWhile with else:")
i = 0
while i < 3:
    print(f"Iteration {i}")
    i += 1
else:
    print("Loop completed without break")

# While with break (no else)
print("\nWhile with break (else doesn't run):")
i = 0
while i < 10:
    if i == 2:
        print("Breaking")
        break
    print(i)
    i += 1
else:
    print("This won't print (we used break)")


# ============================================================================
# CHECKPOINT 6: Nested Loops & Loop Patterns
# ============================================================================
"""
Loops can contain other loops (nested).

Patterns:
  - For-for: Process 2D data (lists of lists)
  - For-while: Less common, be careful with complexity
  - Loops with conditionals: Filter or process selectively

Avoid deep nesting—extract to functions!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Nested for loops: 2D iteration
print("2D iteration (matrix):")
matrix: list[list[int]] = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

for row in matrix:
    for value in row:
        print(value, end=" ")
    print()  # Newline after each row

# Find value in nested list
print("\nSearching in 2D:")
search_val = 5
for i, row in enumerate(matrix):
    for j, val in enumerate(row):
        if val == search_val:
            print(f"Found {search_val} at position ({i}, {j})")

# For with conditional
print("\nFor loop with if (filter):")
numbers = [1, 2, 3, 4, 5, 6]
for num in numbers:
    if num % 2 == 0:
        print(f"{num} is even")


# ============================================================================
# CHECKPOINT 7: Production Context — Loops in Real Code
# ============================================================================
"""
In production, you'll use loops for:

1. PROCESSING DATA:
   for user in users:
       process_user(user)

2. BUILDING RESULTS:
   results = []
   for item in items:
       results.append(transform(item))
   # Better: Use list comprehension [transform(x) for x in items]

3. SEARCHING/FILTERING:
   for item in items:
       if item.valid:
           handle(item)

4. BATCH OPERATIONS (FastAPI):
   for row in csv_data:
       try:
           db.add(User(**row))
       except ValueError:
           log.error(f"Invalid row: {row}")

5. RETRYING WITH WHILE:
   attempts = 0
   while attempts < 3:
       try:
           result = api_call()
           break
       except Exception:
           attempts += 1

Good practices:
  ✓ Use list comprehensions for simple transformations
  ✓ Extract complex loop logic to functions
  ✓ Use enumerate() when you need index
  ✓ Always add error handling in production loops
  ✓ Log progress for long-running loops
"""

print("\n🚀 Production Loop Patterns:")
print("  1. Use for loops for iterating collections")
print("  2. Use list comprehensions for transformations")
print("  3. Use while loops for retries or complex conditions")
print("  4. Always add error handling in batch operations")
print("  5. Break complex loops into separate functions")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Create a list of numbers 1-10
2. Loop through and print only even numbers
3. Use enumerate to print with position
4. Create nested list: [[1,2], [3,4], [5,6]]
5. Loop through and print all values (nested)
6. Use zip() to pair names with ages
7. Write while loop that counts down from 5 to 1

Example outputs:
  Even: 2, 4, 6, 8, 10
  With index: 1: 2, 3: 4, 5: 6
  etc.
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
FOR LOOPS:
  ✓ for item in collection: iterates each item
  ✓ range(n) for numeric iteration
  ✓ enumerate() for index + value
  ✓ zip() for parallel iteration from multiple collections

WHILE LOOPS:
  ✓ while condition: repeats while True
  ✓ break exits loop immediately
  ✓ continue skips to next iteration
  ✓ else runs if loop completes without break

BEST PRACTICES:
  ✓ Use for loops for collections, while for conditions
  ✓ Use enumerate() when position matters
  ✓ Use zip() to process parallel sequences
  ✓ Avoid deep nesting—extract to functions
  ✓ Use list comprehension for simple transformations
  ✓ Always handle errors in production loops
  ✓ Log progress for long-running operations

Next lesson: List Comprehensions (simpler loops for transformations)
"""


# ============================================================================
# This block only runs when you execute: python 02_loops.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 02_loops.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 For Loop Over List:")
    items = ["apple", "banana", "orange"]
    for item in items:
        print(f"  {item}")
    
    print("\n🔢 Range Loop:")
    for i in range(1, 4):
        print(f"  Count {i}")
    
    print("\n📍 Enumerate (with index):")
    for i, item in enumerate(items):
        print(f"  [{i}] {item}")
    
    print("\n⚡ Zip (parallel):")
    names = ["Alice", "Bob"]
    ages = [30, 25]
    for name, age in zip(names, ages):
        print(f"  {name}: {age}")
    
    print("\n🔄 While Loop:")
    count = 0
    while count < 3:
        count += 1
        print(f"  Iteration {count}")
    
    print("\n✅ Loops Complete!")
