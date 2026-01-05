"""TypeVar. Generic classes and functions. Protocol for structural typing."""

from typing import TypeVar, Generic, Protocol, Union, Callable, Any

# === TYPEVAR: GENERIC FUNCTIONS ===

T = TypeVar('T')

def first_element(items: list[T]) -> T:
    """Return first element. Type preserved."""
    return items[0]

# Type checker knows return type matches input type
nums: int = first_element([1, 2, 3])  # Type: int
assert nums == 1

strs: str = first_element(["a", "b"])  # Type: str
assert strs == "a"


T1 = TypeVar('T1')
T2 = TypeVar('T2')

def pair(a: T1, b: T2) -> tuple[T1, T2]:
    """Create tuple of two different types."""
    return (a, b)

result: tuple[int, str] = pair(42, "hello")
assert result == (42, "hello")


def swap(a: T1, b: T2) -> tuple[T2, T1]:
    """Swap two values."""
    return (b, a)

swapped: tuple[str, int] = swap(5, "five")
assert swapped == ("five", 5)


# === GENERIC CLASSES ===

class Stack(Generic[T]):
    """Type-safe stack."""
    
    def __init__(self) -> None:
        self._items: list[T] = []
    
    def push(self, item: T) -> None:
        self._items.append(item)
    
    def pop(self) -> T:
        return self._items.pop()
    
    def is_empty(self) -> bool:
        return len(self._items) == 0
    
    def __repr__(self) -> str:
        return f"Stack({self._items})"

# Type-safe: compile-time errors if wrong type
int_stack: Stack[int] = Stack[int]()
int_stack.push(1)
int_stack.push(2)
assert int_stack.pop() == 2
assert int_stack.pop() == 1
assert int_stack.is_empty()

str_stack: Stack[str] = Stack[str]()
str_stack.push("a")
str_stack.push("b")
assert str_stack.pop() == "b"


class Pair(Generic[T1, T2]):
    """Tuple-like container with two typed elements."""
    
    def __init__(self, first: T1, second: T2) -> None:
        self.first: T1 = first
        self.second: T2 = second
    
    def swap(self) -> "Pair[T2, T1]":
        return Pair(self.second, self.first)

pair_int_str: Pair[int, str] = Pair(42, "answer")
assert pair_int_str.first == 42
assert pair_int_str.second == "answer"

swapped_pair: Pair[str, int] = pair_int_str.swap()
assert swapped_pair.first == "answer"
assert swapped_pair.second == 42


# === PROTOCOL: STRUCTURAL TYPING ===

class Drawable(Protocol):
    """Protocol: anything with draw() method."""
    
    def draw(self) -> str:
        ...

class Circle:
    def draw(self) -> str:
        return "Drawing circle"

class Square:
    def draw(self) -> str:
        return "Drawing square"

class Triangle:
    def draw(self) -> str:
        return "Drawing triangle"

def render(obj: Drawable) -> str:
    """Render any object with draw() method."""
    return obj.draw()

# Works: Protocol allows any type with matching method signature
assert render(Circle()) == "Drawing circle"
assert render(Square()) == "Drawing square"
assert render(Triangle()) == "Drawing triangle"


class Comparable(Protocol):
    """Protocol: anything comparable."""
    
    def __lt__(self, other: Any) -> bool:
        ...

def find_min(items: list[Comparable]) -> Comparable:
    """Find minimum (works with any comparable type)."""
    return min(items)

assert find_min([5, 2, 8, 1]) == 1
assert find_min(["dog", "apple", "zebra"]) == "apple"


class Container(Protocol[T]):
    """Protocol: container with __getitem__ and __len__."""
    
    def __getitem__(self, index: int) -> T:
        ...
    
    def __len__(self) -> int:
        ...

def process_container(container: Container[int]) -> int:
    """Works with any container."""
    return sum(container[i] for i in range(len(container)))

assert process_container([1, 2, 3, 4, 5]) == 15
assert process_container((10, 20, 30)) == 60


# === TYPE ALIASES ===

UserId: type[int] = int
Username: type[str] = str
Score: type[float] = float

user_id: UserId = 12345
username: Username = "alice"
score: Score = 95.5

# For complex types
from typing import TypeAlias

JSONValue: TypeAlias = Union[str, int, float, bool, None, dict[str, Any], list[Any]]

config: JSONValue = {"host": "localhost", "port": 8080, "debug": True}
assert isinstance(config, dict)

data: JSONValue = [1, "two", 3.0, None, {"key": "value"}]
assert isinstance(data, list)


# === UNION TYPES ===

def process_id(user_id: int | str) -> str:
    """Accept int or string ID."""
    return f"ID: {user_id}"

assert process_id(42) == "ID: 42"
assert process_id("user123") == "ID: user123"


# === OPTIONAL (UNION WITH NONE) ===

def greet(name: str | None = None) -> str:
    """Greet user (optional name)."""
    if name is None:
        return "Hello, stranger!"
    return f"Hello, {name}!"

assert greet("Alice") == "Hello, Alice!"
assert greet() == "Hello, stranger!"
assert greet(None) == "Hello, stranger!"


# === CALLABLE TYPES ===

def apply_twice(func: Callable[[int], int], value: int) -> int:
    """Apply function twice."""
    return func(func(value))

def double(x: int) -> int:
    return x * 2

result: int = apply_twice(double, 5)
assert result == 20  # 5 * 2 = 10, 10 * 2 = 20

def map_over_items(transform: Callable[[str], int], items: list[str]) -> list[int]:
    """Transform list of strings to ints."""
    return [transform(item) for item in items]

lengths: list[int] = map_over_items(len, ["a", "bb", "ccc"])
assert lengths == [1, 2, 3]


# === COMBINING GENERICS WITH PROTOCOL ===

class ProcessorProto(Protocol[T]):
    """Protocol: anything that processes T."""
    
    def process(self, item: T) -> T:
        ...

class UpperProcessor:
    def process(self, item: str) -> str:
        return item.upper()

class DoubleProcessor:
    def process(self, item: int) -> int:
        return item * 2

def apply_processor(processor: ProcessorProto[T], item: T) -> T:
    """Apply processor to item."""
    return processor.process(item)

assert apply_processor(UpperProcessor(), "hello") == "HELLO"
assert apply_processor(DoubleProcessor(), 21) == 42


if __name__ == "__main__":
    print("✓ All generics examples work!")
