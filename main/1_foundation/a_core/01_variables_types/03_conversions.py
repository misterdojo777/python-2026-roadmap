"""
Type Conversions and Pitfalls - Lesson 3
=========================================

Learn to convert between types and avoid common mistakes.

Topics:
- Type conversion functions (int, float, str, bool)
- String formatting
- Common pitfalls and solutions
- Best practices

Time: 25 minutes
"""


### TYPE CONVERSION BASICS ###

# Converting to int
number_str: str = "42"
number_int: int = int(number_str)  # 42

float_val: float = 3.7
int_from_float: int = int(float_val)  # 3 (truncates, doesn't round!)

# Converting to float
int_val: int = 42
float_from_int: float = float(int_val)  # 42.0

str_float: str = "3.14"
float_from_str: float = float(str_float)  # 3.14

# Converting to str
num: int = 42
str_from_int: str = str(num)  # "42"

pi: float = 3.14159
str_from_float: str = str(pi)  # "3.14159"

# Converting to bool
bool_from_int: bool = bool(1)  # True
bool_from_zero: bool = bool(0)  # False
bool_from_str: bool = bool("hello")  # True
bool_from_empty: bool = bool("")  # False


### TRUTHINESS AND FALSINESS ###

# Falsy values (evaluate to False in boolean context)
# - False
# - None
# - 0, 0.0
# - "", [], {}, set()

# Everything else is Truthy (evaluates to True)

def check_truthiness(value: object) -> None:
    """Check if a value is truthy or falsy."""
    if value:
        print(f"{value} is truthy")
    else:
        print(f"{value} is falsy")

number = 10
numbercheck = check_truthiness(None)


### STRING FORMATTING ###

# f-strings (Python 3.6+, BEST!)
name: str = "Alice"
age: int = 30
formatted: str = f"{name} is {age} years old"

# Number formatting
price: float = 1234.56
formatted_price: str = f"${price:,.2f}"  # "$1,234.56"

percentage: float = 0.873
formatted_percent: str = f"{percentage:.1%}"  # "87.3%"

# Alignment and padding
left: str = f"{'left':<10}"  # "left      "
right: str = f"{'right':>10}"  # "     right"
center: str = f"{'center':^10}"  # "  center  "

print(left)
print(right)
print(center)

# Binary, octal, hex
num: int = 255
binary: str = f"{num:b}"  # "11111111"
octal: str = f"{num:o}"  # "377"
hexadecimal: str = f"{num:x}"  # "ff"


### SAFE CONVERSIONS ###

def safe_int(value: str, default: int = 0) -> int:
    """
    Safely convert string to int.

    Returns default value if conversion fails.
    """
    try:
        return int(value)
    except ValueError:
        return default


def safe_float(value: str, default: float = 0.0) -> float:
    """
    Safely convert string to float.

    Returns default value if conversion fails.
    """
    try:
        return float(value)
    except ValueError:
        return default


### COMMON PITFALLS ###

### Pitfall 1: Integer division vs float division ###
result_float: float = 7 / 2  # 3.5 (float division, even with ints!)
result_floor: int = 7 // 2  # 3 (floor division, rounds down)
remainder: int = 7 % 2  # 1 (modulo, remainder)


### Pitfall 2: String concatenation with other types ###
num: int = 42

# This causes TypeError:
# bad = "The answer is " + num  # Can't concatenate str and int

# Solutions:
good1: str = "The answer is " + str(num)  # Convert to string
good2: str = f"The answer is {num}"  # f-string (BEST!)


### Pitfall 3: Float precision ###
# Floating-point arithmetic is not always exact
result: float = 0.1 + 0.2  # 0.30000000000000004 (not exactly 0.3!)

# Solution: Use epsilon comparison for equality
def float_equals(a: float, b: float, epsilon: float = 1e-9) -> bool:
    """Check if two floats are approximately equal."""
    return abs(a - b) < epsilon


# For money, use integers (cents) or Decimal, not float!
from decimal import Decimal

price1: Decimal = Decimal("19.99")
price2: Decimal = Decimal("5.01")
total: Decimal = price1 + price2  # Exact: 25.00


### Pitfall 4: Variable name shadowing ###
# Don't name variables after built-in types!
# str = "bad idea"  # Now you can't use str() function!
# list = [1, 2, 3]  # Now you can't create lists!
# int = 42  # Now you can't use int()!

# Use descriptive names instead:
user_str: str = "good idea"
numbers_list: list[int] = [1, 2, 3]
count_int: int = 42


### Pitfall 5: Mutable default arguments ###
# BAD: Mutable default argument
# def append_to_list(item: int, lst: list[int] = []) -> list[int]:
#     lst.append(item)
#     return lst

# GOOD: Use None and create new list
def append_to_list(item: int, lst: list[int] | None = None) -> list[int]:
    """Append item to list. Creates new list if None."""
    if lst is None:
        lst = []
    lst.append(item)
    return lst


if __name__ == "__main__":
    ### Type conversion examples ###

    # String to number
    user_input: str = "42"
    number: int = int(user_input)
    print(f"Converted '{user_input}' to {number}")

    # Number to string
    count: int = 100
    message: str = f"You have {count} items"
    print(message)

    # Float to int (truncation)
    price_float: float = 19.99
    price_cents: int = int(price_float * 100)  # 1999 cents
    print(f"${price_float} = {price_cents} cents")

    # Safe conversion
    invalid: str = "not a number"
    result: int = safe_int(invalid, default=0)
    print(f"safe_int('{invalid}') = {result}")

    # Truthiness examples
    check_truthiness(0)  # Falsy
    check_truthiness("")  # Falsy
    check_truthiness([])  # Falsy
    check_truthiness(42)  # Truthy
    check_truthiness("hello")  # Truthy
    check_truthiness([1, 2, 3])  # Truthy

    # String formatting
    name: str = "Alice"
    age: int = 30
    height: float = 5.7

    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Height: {height:.1f}ft")

    # Money formatting
    amount: float = 1234.56
    print(f"Price: ${amount:,.2f}")

    # Percentage formatting
    score: float = 0.875
    print(f"Score: {score:.1%}")

    # Division types
    print(f"7 / 2 = {7 / 2}")  # 3.5 (float division)
    print(f"7 // 2 = {7 // 2}")  # 3 (floor division)
    print(f"7 % 2 = {7 % 2}")  # 1 (modulo)

    # Float precision
    result: float = 0.1 + 0.2
    print(f"0.1 + 0.2 = {result}")  # 0.30000000000000004
    print(f"Is it 0.3? {float_equals(result, 0.3)}")  # True

    # Decimal for exact arithmetic
    price1: Decimal = Decimal("19.99")
    price2: Decimal = Decimal("5.01")
    total: Decimal = price1 + price2
    print(f"Exact total: ${total}")

    # Number base conversions
    num: int = 255
    print(f"Decimal: {num}")
    print(f"Binary: {num:b}")
    print(f"Octal: {num:o}")
    print(f"Hexadecimal: {num:x}")

    # Alignment
    print(f"{'Left':<10} aligned")
    print(f"{'Right':>10} aligned")
    print(f"{'Center':^10} aligned")

    # Practical: User profile formatter
    def format_profile(
        name: str,
        age: int,
        balance: float,
        is_premium: bool,
    ) -> str:
        """Format a user profile with proper type conversions."""
        status: str = "Premium" if is_premium else "Free"
        return f"{name} ({age}y) - Balance: ${balance:,.2f} - {status}"

    profile: str = format_profile("Alice", 30, 1234.56, True)
    print(f"\n{profile}")


# TRY IT YOURSELF:
# 1. Convert "3.14" to float, then to int - what happens?
# 2. Create a function that safely converts any input to bool
# 3. Format a number with 3 decimal places and thousand separators
# 4. Test float precision: calculate 0.1 + 0.1 + 0.1 == 0.3
# 5. Use Decimal to calculate: 19.99 * 3
