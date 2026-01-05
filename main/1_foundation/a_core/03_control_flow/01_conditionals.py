"""
Conditionals - Foundation Lesson 4a
====================================

Master conditional logic with if/elif/else.

🎯 Learning Objectives:
  ✓ Understand boolean logic (True/False)
  ✓ Use comparison operators (<, >, ==, !=, <=, >=)
  ✓ Use logical operators (and, or, not)
  ✓ Write if/elif/else statements
  ✓ Understand truthiness and falsy values
  ✓ Apply validation patterns and guards
  ✓ Use match/case for pattern matching (Python 3.10+)
  ✓ Handle errors in conditional logic

⏱️ Time: 25 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-3 (Variables, Types, Data Structures)
"""

# ============================================================================
# CHECKPOINT 1: Boolean Values & Comparison Operators
# ============================================================================
"""
A BOOLEAN is either True or False.

Comparison operators return booleans:
  ==  → Equal
  !=  → Not equal
  <   → Less than
  >   → Greater than
  <=  → Less than or equal
  >=  → Greater than or equal

Remember: = is assignment, == is comparison!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Create booleans
is_active: bool = True
is_admin: bool = False

print(f"is_active: {is_active}, is_admin: {is_admin}")

# Comparisons return booleans
age: int = 25
is_adult: bool = age >= 18
print(f"Is adult: {is_adult}")  # True

# More comparisons
x: int = 10
y: int = 20

print(f"x == y: {x == y}")      # False
print(f"x != y: {x != y}")      # True
print(f"x < y: {x < y}")        # True
print(f"x > y: {x > y}")        # False
print(f"x <= 10: {x <= 10}")    # True

# String comparisons
name: str = "Alice"
print(f"name == 'Alice': {name == 'Alice'}")  # True
print(f"name != 'Bob': {name != 'Bob'}")      # True


# ============================================================================
# CHECKPOINT 2: Logical Operators (and, or, not)
# ============================================================================
"""
Combine boolean expressions with logical operators:

  and  → Both must be True
  or   → At least one must be True
  not  → Opposite (inverts True/False)

Truth tables:
  True and True   → True
  True and False  → False
  False and False → False
  
  True or False   → True
  False or False  → False
  
  not True        → False
  not False       → True
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# AND: both must be True
age: int = 25
has_license: bool = True

can_drive: bool = age >= 18 and has_license
print(f"Can drive: {can_drive}")  # True

can_rent_car: bool = age >= 25 and has_license
print(f"Can rent car (age 25+): {can_rent_car}")  # True

# OR: at least one must be True
is_vip: bool = False
is_staff: bool = True

has_access: bool = is_vip or is_staff
print(f"Has access: {has_access}")  # True

# NOT: invert
is_logged_in: bool = True
is_guest: bool = not is_logged_in
print(f"Is guest: {is_guest}")  # False

# Combining all three
score: int = 85
time_limit_reached: bool = True

passed_with_time: bool = score >= 70 and not time_limit_reached
print(f"Passed with time left: {passed_with_time}")  # True


# ============================================================================
# CHECKPOINT 3: If/Elif/Else Statements
# ============================================================================
"""
Control flow based on conditions:

  if condition:
      # Run if True
  elif condition2:
      # Run if condition2 True (and condition was False)
  else:
      # Run if all above were False

Only ONE block executes. Use elif for multiple conditions.
"""

# 🎮 TRY IT: Select and run with Shift+Enter

score: int = 85

# Basic if/else
if score >= 70:
    print("Passed!")
else:
    print("Failed!")

# If/elif/else for grades
if score >= 90:
    grade: str = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")

# Multiple conditions
age: int = 25
has_income: bool = True

if age >= 18:
    if has_income:
        print("Can apply for credit card")
    else:
        print("Need income to apply for credit card")
else:
    print("Too young for credit card")

# More readable: combine with 'and'
if age >= 18 and has_income:
    print("Approved for credit card")


# ============================================================================
# CHECKPOINT 4: Truthy & Falsy Values
# ============================================================================
"""
In Python, many values are "truthy" or "falsy" without being booleans:

FALSY values (treated as False):
  False, 0, 0.0, "", [], {}, (), None

TRUTHY values (treated as True):
  True, 1, -1, "text", [1], {"a": 1}, (1,), ...

Use this for cleaner code:
  if username:           # True if username is not empty
  if users:              # True if list has items
  if not error:          # True if error is None/False
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# Empty vs. non-empty
username: str = ""
if username:
    print(f"Welcome, {username}")
else:
    print("Please enter username")

# Lists
items: list[int] = []
if items:
    print(f"You have {len(items)} items")
else:
    print("No items to display")

# None check (very common!)
value: str | None = None
if value:
    print(f"Value: {value}")
else:
    print("No value")

# More readable than: if value is not None

# Zero vs. non-zero
count: int = 0
if count:
    print(f"Count: {count}")
else:
    print("Count is zero")


# ============================================================================
# CHECKPOINT 5: Validation Patterns & Guards
# ============================================================================
"""
EARLY RETURN: Exit function early if invalid
GUARD CLAUSE: Check preconditions at function start

Instead of:
  if is_valid:
      # 100 lines of code

Use guard:
  if not is_valid:
      return  # Early exit
  # Rest of code

This makes code more readable and reduces nesting!
"""

# 🎮 TRY IT: Select and run with Shift+Enter

def process_user(user_data: dict[str, str | None]) -> str:
    """Process user with validation."""
    
    # GUARD: Check required fields
    if not user_data.get("name"):
        return "Error: Name required"
    
    if not user_data.get("email"):
        return "Error: Email required"
    
    # GUARD: Validate format
    email: str | None = user_data.get("email")
    if email and "@" not in email:
        return "Error: Invalid email format"
    
    # All checks passed, process user
    name: str | None = user_data.get("name")
    return f"Processing user: {name}"

# Test the function
result1 = process_user({"name": "Alice", "email": "alice@example.com"})
print(result1)  # Processing user: Alice

result2 = process_user({"name": "", "email": "alice@example.com"})
print(result2)  # Error: Name required

result3 = process_user({"name": "Bob", "email": "bob-invalid"})
print(result3)  # Error: Invalid email format


# ============================================================================
# CHECKPOINT 6: Nested Conditions & Complex Logic
# ============================================================================
"""
Conditions can be nested (if inside if) but deep nesting is hard to read.

Instead:
  - Use elif for sequential checks
  - Use logical operators (and, or) to combine
  - Extract to separate functions
  - Use guard clauses (early returns)
"""

# 🎮 TRY IT: Select and run with Shift+Enter

# ❌ HARD TO READ: Deep nesting
user_age: int = 25
has_account: bool = True
has_credit: bool = True

if user_age >= 18:
    if has_account:
        if has_credit:
            print("Can purchase")

# ✓ BETTER: Combine with 'and'
if user_age >= 18 and has_account and has_credit:
    print("Can purchase")

# ✓ BEST: Extract function
def can_purchase(age: int, account: bool, credit: bool) -> bool:
    """Check if user can purchase."""
    if age < 18:
        return False
    if not account:
        return False
    if not credit:
        return False
    return True

if can_purchase(user_age, has_account, has_credit):
    print("Can purchase")


# ============================================================================
# CHECKPOINT 7: Production Context — Error Handling with Conditionals
# ============================================================================
"""
In production code, you'll use conditionals for:

1. VALIDATION (before processing):
   if not email or "@" not in email:
       raise ValueError("Invalid email")

2. CONDITIONAL PROCESSING (FastAPI routes):
   @app.get("/users/{user_id}")
   async def get_user(user_id: int) -> User | None:
       user = db.get(user_id)
       if not user:
           raise HTTPException(404, "Not found")
       return user

3. ERROR HANDLING (after operations):
   if result and result.success:
       return result.data
   else:
       raise Exception(result.error)

4. STATE CHECKS (business logic):
   if order.status == "pending":
       # Can cancel
   elif order.status == "shipped":
       # Cannot cancel
   else:
       # Already delivered

Always check preconditions FIRST (guards), then process.
Fail fast, fail clearly!
"""

print("\n🚀 Production Code Patterns:")
print("  1. Use guards for early returns")
print("  2. Combine conditions with 'and/or'")
print("  3. Check preconditions before expensive operations")
print("  4. Use clear variable names for conditions")
print("  5. Avoid deep nesting (refactor into functions)")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
1. Create a function that takes age, has_license, and has_ticket
2. Validate all are provided (guard clauses)
3. Check if person can watch the movie:
   - Must be 13+ for PG-13
   - Must be 17+ for R-rated
   - Children under 13 must have parent
4. Return appropriate message

Example:
  can_watch(age=16, rating="R", has_parent=False)
  → "Must be 17 for R-rated movies"
  
  can_watch(age=10, rating="PG", has_parent=True)
  → "Can watch with parent"
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
✓ Booleans: True/False
✓ Comparison: ==, !=, <, >, <=, >=
✓ Logical: and, or, not
✓ if/elif/else for conditional flow
✓ Only ONE block executes
✓ Truthy/falsy: empty lists/strings/None are falsy
✓ Guards: check invalid cases first, return early
✓ Combine conditions with 'and/or' instead of nesting
✓ Extract complex logic to separate functions
✓ Production code: validate preconditions, process, handle errors

Next lesson: Loops (for, while)
"""


# ============================================================================
# This block only runs when you execute: python 01_conditionals.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 01_conditionals.py - Full Demonstration")
    print("=" * 70)
    
    print("\n📊 Boolean Logic:")
    age = 25
    print(f"age >= 18: {age >= 18}")
    print(f"age < 18: {age < 18}")
    
    print("\n🔗 Logical Operators:")
    has_license = True
    print(f"age >= 18 and has_license: {age >= 18 and has_license}")
    print(f"age < 21 or has_license: {age < 21 or has_license}")
    
    print("\n✏️  If/Elif/Else:")
    score = 85
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "F"
    print(f"Score {score} → Grade {grade}")
    
    print("\n✅ Truthy/Falsy:")
    items = []
    print(f"Empty list is falsy: {bool(items)}")
    items = [1]
    print(f"Non-empty list is truthy: {bool(items)}")
