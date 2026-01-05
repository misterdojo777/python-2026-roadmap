"""List/dict/set comprehensions. Generator expressions. Nested comprehensions."""

from typing import Generator

# === LIST COMPREHENSIONS ===

# Traditional: explicit loop
nums: list[int] = []
for i in range(10):
    nums.append(i * 2)

# Comprehension: one-liner
nums: list[int] = [i * 2 for i in range(10)]
assert nums == [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# With condition (filter)
evens: list[int] = [x for x in range(20) if x % 2 == 0]
assert evens == [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Transform + filter
words: list[str] = ["hello", "world", "python", "code"]
long_upper: list[str] = [w.upper() for w in words if len(w) > 4]
assert long_upper == ["HELLO", "WORLD", "PYTHON"]

# Multiple conditions
multiples_15: list[int] = [x for x in range(50) if x % 3 == 0 if x % 5 == 0]
assert multiples_15 == [0, 15, 30, 45]


# === DICTIONARY COMPREHENSIONS ===

# Create from list
squares: dict[int, int] = {n: n**2 for n in range(1, 6)}
assert squares == {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Transform existing dict
prices: dict[str, float] = {"apple": 1.50, "banana": 0.75, "orange": 2.00}
prices_10pct_more: dict[str, float] = {item: price * 1.1 for item, price in prices.items()}
assert abs(prices_10pct_more["apple"] - 1.65) < 0.01

# Filter dict
expensive: dict[str, float] = {item: price for item, price in prices.items() if price > 1.0}
assert expensive == {"apple": 1.50, "orange": 2.00}

# Swap keys/values
swapped: dict[int, str] = {v: k for k, v in {"a": 1, "b": 2, "c": 3}.items()}
assert swapped == {1: "a", 2: "b", 3: "c"}

# From two lists (zip)
names: list[str] = ["Alice", "Bob", "Charlie"]
ages: list[int] = [30, 25, 35]
person_ages: dict[str, int] = {name: age for name, age in zip(names, ages)}
assert person_ages == {"Alice": 30, "Bob": 25, "Charlie": 35}


# === SET COMPREHENSIONS ===

# Remove duplicates + transform
nums: list[int] = [1, 2, 2, 3, 3, 3, 4, 5, 5]
unique_squares: set[int] = {n**2 for n in nums}
assert unique_squares == {1, 4, 9, 16, 25}

# Characters from string
unique_alpha: set[str] = {c for c in "hello world" if c.isalpha()}
assert "h" in unique_alpha and "o" in unique_alpha and " " not in unique_alpha

# Vowels
vowels: set[str] = {c for c in "education" if c in "aeiou"}
assert vowels == {"a", "e", "i", "o", "u"}


# === GENERATOR EXPRESSIONS ===

# Memory-efficient: lazy evaluation
# List comprehension creates all items at once
list_comp: list[int] = [x**2 for x in range(1000000)]

# Generator creates items on-demand
gen_expr: Generator[int, None, None] = (x**2 for x in range(1000000))

# Common use: sum large sequence without storing all values
total: int = sum(x**2 for x in range(1000))
assert total == 333_833_500

# Memory comparison: generators are much lighter for large datasets


# === NESTED COMPREHENSIONS ===

# Flatten 2D list
matrix: list[list[int]] = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened: list[int] = [num for row in matrix for num in row]
assert flattened == [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Multiplication table
mult_table: list[list[int]] = [[i * j for j in range(1, 4)] for i in range(1, 4)]
assert mult_table == [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# Cartesian product with filter
colors: list[str] = ["red", "green", "blue"]
sizes: list[str] = ["S", "M", "L"]
combinations: list[str] = [f"{c}-{s}" for c in colors for s in sizes]
assert len(combinations) == 9 and "red-S" in combinations


# === PRACTICAL EXAMPLES ===

# Data cleaning
dirty: list[str] = ["  Alice  ", "BOB", "  charlie  ", ""]
clean: list[str] = [name.strip().title() for name in dirty if name.strip()]
assert clean == ["Alice", "Bob", "Charlie"]

# Extract from list of dicts
users: list[dict[str, str | int]] = [
    {"name": "Alice", "age": 30, "city": "NYC"},
    {"name": "Bob", "age": 25, "city": "LA"},
    {"name": "Charlie", "age": 35, "city": "NYC"}
]
nyc_users: list[str] = [u["name"] for u in users if u["city"] == "NYC"]
assert nyc_users == ["Alice", "Charlie"]

ages_dict: dict[str, int] = {u["name"]: u["age"] for u in users}
assert ages_dict == {"Alice": 30, "Bob": 25, "Charlie": 35}

# Word lengths
sentence: str = "The quick brown fox"
word_lengths: dict[str, int] = {w: len(w) for w in sentence.split()}
assert word_lengths == {"The": 3, "quick": 5, "brown": 5, "fox": 3}

# FizzBuzz
fizzbuzz: list[str | int] = [
    "FizzBuzz" if i % 15 == 0
    else "Fizz" if i % 3 == 0
    else "Buzz" if i % 5 == 0
    else i
    for i in range(1, 16)
]
assert fizzbuzz[0] == 1
assert fizzbuzz[2] == "Fizz"
assert fizzbuzz[4] == "Buzz"
assert fizzbuzz[14] == "FizzBuzz"

# Matrix transpose
matrix: list[list[int]] = [[1, 2, 3], [4, 5, 6]]
transposed: list[list[int]] = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
assert transposed == [[1, 4], [2, 5], [3, 6]]

# With enumerate
indexed: list[tuple[int, str]] = [(i, s.upper()) for i, s in enumerate(["apple", "banana"])]
assert indexed == [(0, "APPLE"), (1, "BANANA")]

# Convert strings to ints
str_nums: list[str] = ["1", "2", "3", "4"]
int_nums: list[int] = [int(n) for n in str_nums]
assert int_nums == [1, 2, 3, 4]


if __name__ == "__main__":
    print("✓ All comprehension examples work!")
    print(f"Squares: {squares}")
    print(f"NYC users: {nyc_users}")
    print(f"FizzBuzz: {fizzbuzz}")
    print(f"Transposed: {transposed}")
