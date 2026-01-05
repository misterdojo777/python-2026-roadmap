"""
Module 07: Decorators
======================

Master Python decorators from basics to advanced:
- Function decorators
- Decorator syntax (@decorator)
- functools.wraps
- Decorators with arguments (decorator factories)
- Class decorators
- Multiple decorators
- Practical use cases

Prerequisites: All Foundation Core + Module 06 (Comprehensions)
Time: 1.5-2 hours
"""

from functools import wraps
from typing import Any, Callable
import time


### BASIC FUNCTION DECORATORS ###

# A decorator is a function that takes a function and returns a new function
def simple_decorator(func: Callable[[], str]) -> Callable[[], str]:
    """A simple decorator that wraps a function."""
    def wrapper() -> str:
        result: str = func()
        return result
    return wrapper


### DECORATORS WITH FUNCTOOLS.WRAPS ###

# Always use @wraps to preserve function metadata

def bad_decorator(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator without @wraps (loses function metadata)."""
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        return func(*args, **kwargs)
    return wrapper


def good_decorator(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator with @wraps (preserves function metadata)."""
    @wraps(func)  # This is important!
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        return func(*args, **kwargs)
    return wrapper


@bad_decorator
def bad_func() -> None:
    """This docstring will be lost!"""
    pass


@good_decorator
def good_func() -> None:
    """This docstring is preserved!"""
    pass


### PRACTICAL DECORATORS ###

# Timer decorator
def timer(func: Callable[..., Any]) -> Callable[..., Any]:
    """Measure execution time of a function."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start: float = time.time()
        result: Any = func(*args, **kwargs)
        end: float = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper


# Logger decorator
def logger(func: Callable[..., Any]) -> Callable[..., Any]:
    """Log function calls with arguments."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        args_repr: list[str] = [repr(a) for a in args]
        kwargs_repr: list[str] = [f"{k}={v!r}" for k, v in kwargs.items()]
        signature: str = ", ".join(args_repr + kwargs_repr)
        print(f"Calling {func.__name__}({signature})")
        result: Any = func(*args, **kwargs)
        print(f"{func.__name__} returned {result!r}")
        return result
    return wrapper


### DECORATORS WITH ARGUMENTS (DECORATOR FACTORIES) ###



def repeat(times: int) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator factory that repeats function execution."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for _ in range(times):
                result: Any = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(times=3)
def greet(name: str) -> None:
    """Greet someone."""
    print(f"  Hello, {name}!")


greet("Alice")


# Customizable logger
def log_with_prefix(prefix: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Add custom prefix to log messages."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            print(f"  [{prefix}] Calling {func.__name__}")
            result: Any = func(*args, **kwargs)
            print(f"  [{prefix}] Done")
            return result
        return wrapper
    return decorator


@log_with_prefix("API")
def fetch_data() -> str:
    """Fetch data from API."""
    return "data"


fetch_data()


### MULTIPLE DECORATORS (STACKING) ###



@timer
@logger
def process_data(data: list[int]) -> int:
    """Process some data."""
    return sum(data)


result = process_data([1, 2, 3, 4, 5])


### CLASS DECORATORS ###



def singleton(cls: type) -> Callable[..., Any]:
    """Decorator to make a class a singleton."""
    instances: dict[type, Any] = {}

    @wraps(cls)
    def get_instance(*args: Any, **kwargs: Any) -> Any:
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return get_instance


@singleton
class Database:
    """Database connection (singleton pattern)."""

    def __init__(self) -> None:
        """Initialize database."""
        print("  Creating database connection")
        self.connection = "Connected"


db1: Database = Database()
db2: Database = Database()  # Same instance!
print(f"  Same instance? {db1 is db2}")


# Add methods to class with decorator
def add_repr(cls: type) -> type:
    """Add __repr__ method to class."""
    def __repr__(self: Any) -> str:
        attrs: str = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{cls.__name__}({attrs})"

    cls.__repr__ = __repr__
    return cls


@add_repr
class Person:
    """Person class with auto-generated repr."""

    def __init__(self, name: str, age: int) -> None:
        """Initialize person."""
        self.name: str = name
        self.age: int = age


person: Person = Person("Alice", 30)
print(f"  {person!r}")


### PRACTICAL USE CASES ###



# Caching/memoization
def memoize(func: Callable[..., Any]) -> Callable[..., Any]:
    """Cache function results."""
    cache: dict[Any, Any] = {}

    @wraps(func)
    def wrapper(*args: Any) -> Any:
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    return wrapper


@memoize
def fibonacci(n: int) -> int:
    """Calculate Fibonacci number (cached)."""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print(f"  fibonacci(30) = {fibonacci(30)}")  # Fast with caching!


# Validation decorator
def validate_positive(func: Callable[[int], int]) -> Callable[[int], int]:
    """Ensure argument is positive."""
    @wraps(func)
    def wrapper(n: int) -> int:
        if n < 0:
            raise ValueError("Number must be positive")
        return func(n)
    return wrapper


@validate_positive
def square_root(n: int) -> float:
    """Calculate square root."""
    return n ** 0.5


try:
    print(f"  sqrt(16) = {square_root(16)}")
    square_root(-4)  # Raises ValueError
except ValueError as e:
    print(f"  Error: {e}")


# Retry decorator
def retry(max_attempts: int = 3) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Retry function on failure."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"  Attempt {attempt + 1} failed: {e}")
                    if attempt == max_attempts - 1:
                        raise
            return None
        return wrapper
    return decorator


@retry(max_attempts=3)
def unreliable_function(fail_times: int = 0) -> str:
    """Function that fails first N times."""
    global call_count
    call_count = getattr(unreliable_function, 'call_count', 0)
    call_count += 1
    unreliable_function.call_count = call_count

    if call_count <= fail_times:
        raise Exception("Simulated failure")
    return "Success"


unreliable_function.call_count = 0
result = unreliable_function(fail_times=2)
print(f"  Final result: {result}")


### PROPERTY DECORATORS ###



class Temperature:
    """Temperature with property decorators."""

    def __init__(self, celsius: float) -> None:
        """Initialize temperature."""
        self._celsius: float = celsius

    @property
    def celsius(self) -> float:
        """Get Celsius (property decorator)."""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        """Set Celsius with validation."""
        if value < -273.15:
            raise ValueError("Below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        """Computed property."""
        return (self._celsius * 9/5) + 32


temp: Temperature = Temperature(25)
print(f"  {temp.celsius}°C = {temp.fahrenheit}°F")


# EXERCISES: TRY IT YOURSELF


# Exercise 1: Debug decorator
# Create a decorator that prints function name, arguments, and return value

# Your code here:
# def debug(func):
#     pass


# Exercise 2: Count calls decorator
# Create a decorator that counts how many times a function is called

# Your code here:
# def count_calls(func):
#     pass


# Exercise 3: Slow down decorator
# Create a decorator that adds a delay before function execution

# Your code here:
# def slow_down(seconds: float):
#     pass


# Exercise 4: Type check decorator
# Create a decorator that validates argument types

# Your code here:
# def type_check(*expected_types):
#     pass


# Exercise 5: Rate limit decorator
# Create a decorator that limits function calls to N per second

# Your code here:
# def rate_limit(calls_per_second: int):
#     pass


if __name__ == "__main__":
    ### Practical examples ###

    # Basic decorator
    print("Basic decorator:")
    @simple_decorator
    def say_hello():
        print("  Hello!")
        return "Done"
    say_hello()

    # Metadata preservation
    print("\n@wraps preserves metadata:")
    print(f"  bad_func.__name__ = {bad_func.__name__}")  # 'wrapper' - wrong!
    print(f"  good_func.__name__ = {good_func.__name__}")  # 'good_func' - correct!

    # Timer decorator
    print("\nTimer decorator:")
    @timer
    def slow_function():
        return sum(range(1000000))
    slow_function()

    # Logger decorator
    print("\nLogger decorator:")
    @logger
    def add_numbers(a: int, b: int) -> int:
        return a + b
    add_numbers(5, 3)

    # Decorator with arguments
    print("\nRepeat decorator:")
    @repeat(times=3)
    def greet(name: str):
        print(f"  Hello, {name}!")
    greet("Alice")


# TRY IT YOURSELF:
# 1. Create a @debug decorator that prints function name, args, kwargs, and return value
# 2. Create a @count_calls decorator that tracks how many times a function is called
# 3. Create a @slow_down decorator that adds a delay before function execution
# 4. Create a @type_check decorator that validates argument types
# 5. Create a @rate_limit decorator that limits function calls to N per second
