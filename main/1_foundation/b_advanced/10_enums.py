"""Enum classes. IntEnum, StrEnum. Auto values. State management patterns."""

from enum import Enum, IntEnum, StrEnum, auto, Flag

# === BASIC ENUMS ===

class Color(Enum):
    """Named constants instead of magic values."""
    RED: int = 1
    GREEN: int = 2
    BLUE: int = 3

favorite: Color = Color.BLUE
assert favorite == Color.BLUE
assert favorite.name == "BLUE"
assert favorite.value == 3

# Can iterate
colors: list[Color] = [c for c in Color]
assert len(colors) == 3


class Status(Enum):
    """Status states (auto values)."""
    PENDING: int = auto()
    ACTIVE: int = auto()
    DONE: int = auto()

# auto() generates unique values automatically
assert Status.PENDING.value == 1
assert Status.ACTIVE.value == 2
assert Status.DONE.value == 3

# Useful for iteration
statuses: list[Status] = list(Status)
assert len(statuses) == 3


# === STRING ENUMS ===

class Environment(StrEnum):
    """String values without manual assignment."""
    DEV: str = "development"
    STAGING: str = "staging"
    PROD: str = "production"

env: Environment = Environment.PROD
assert env == "production"  # Can use as string directly
assert env.value == "production"
assert env.name == "PROD"


class HTTPMethod(StrEnum):
    """HTTP methods as strings."""
    GET: str = "GET"
    POST: str = "POST"
    PUT: str = "PUT"
    DELETE: str = "DELETE"

method: HTTPMethod = HTTPMethod.POST
assert method == "POST"  # Works as string


# === INT ENUMS ===

class Priority(IntEnum):
    """Numeric priority levels."""
    LOW: int = 1
    MEDIUM: int = 2
    HIGH: int = 3
    CRITICAL: int = 4

# Can use in numeric contexts
p: Priority = Priority.HIGH
assert p > Priority.LOW
assert p + 10 == 13  # Can do math!

priorities: list[Priority] = sorted([Priority.LOW, Priority.CRITICAL, Priority.MEDIUM])
assert priorities[0] == Priority.LOW


# === FLAGS ===

class Permission(Flag):
    """Bitwise flags for permissions."""
    READ: int = auto()
    WRITE: int = auto()
    EXECUTE: int = auto()

user_perms: Permission = Permission.READ | Permission.WRITE
assert Permission.READ in user_perms
assert Permission.EXECUTE not in user_perms

admin_perms: Permission = Permission.READ | Permission.WRITE | Permission.EXECUTE
assert admin_perms >= user_perms


# === ENUM COMPARISON ===

class UserRole(Enum):
    ADMIN: str = "admin"
    USER: str = "user"
    GUEST: str = "guest"

role: UserRole = UserRole.ADMIN
assert role == UserRole.ADMIN
assert role != UserRole.USER

# Compare by identity
assert role is UserRole.ADMIN


# === ENUM IN DATA STRUCTURES ===

# Using enum in list of dicts
tasks: list[dict[str, str | Status]] = [
    {"name": "task1", "status": Status.PENDING},
    {"name": "task2", "status": Status.ACTIVE},
    {"name": "task3", "status": Status.DONE}
]

pending_tasks: list[dict[str, str | Status]] = [t for t in tasks if t["status"] == Status.PENDING]
assert len(pending_tasks) == 1

# Using enum as dict key
status_counts: dict[Status, int] = {
    Status.PENDING: 2,
    Status.ACTIVE: 3,
    Status.DONE: 1
}
assert status_counts[Status.ACTIVE] == 3


# === PATTERN MATCHING WITH ENUMS ===

def describe_status(status: Status) -> str:
    """Match enum values."""
    match status:
        case Status.PENDING:
            return "Waiting to start"
        case Status.ACTIVE:
            return "Currently running"
        case Status.DONE:
            return "Finished"

assert describe_status(Status.PENDING) == "Waiting to start"
assert describe_status(Status.ACTIVE) == "Currently running"


def handle_response(code: int) -> str:
    """Match simple values with match/case."""
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "Server Error"
        case _:
            return "Unknown"

assert handle_response(200) == "OK"
assert handle_response(404) == "Not Found"
assert handle_response(999) == "Unknown"


# === PATTERN MATCHING: SEQUENCES ===

def describe_point(point: tuple[int, int]) -> str:
    """Match coordinate patterns."""
    match point:
        case (0, 0):
            return "Origin"
        case (0, y):
            return f"Y-axis at {y}"
        case (x, 0):
            return f"X-axis at {x}"
        case (x, y):
            return f"Point({x}, {y})"

assert describe_point((0, 0)) == "Origin"
assert describe_point((0, 5)) == "Y-axis at 5"
assert describe_point((3, 0)) == "X-axis at 3"
assert describe_point((2, 3)) == "Point(2, 3)"


# === PATTERN MATCHING: LISTS ===

def describe_list(items: list) -> str:
    """Match list patterns."""
    match items:
        case []:
            return "Empty"
        case [x]:
            return f"Single: {x}"
        case [x, y]:
            return f"Pair: {x}, {y}"
        case [x, *rest]:
            return f"First: {x}, plus {len(rest)} more"

assert describe_list([]) == "Empty"
assert describe_list([1]) == "Single: 1"
assert describe_list([1, 2]) == "Pair: 1, 2"
assert describe_list([1, 2, 3, 4]) == "First: 1, plus 3 more"


# === PATTERN MATCHING: DICTS ===

def describe_person(person: dict) -> str:
    """Match dict patterns."""
    match person:
        case {"name": str(name), "age": int(age)} if age >= 18:
            return f"{name} is an adult"
        case {"name": str(name), "age": int(age)}:
            return f"{name} is a minor"
        case _:
            return "Unknown person"

assert describe_person({"name": "Alice", "age": 30}) == "Alice is an adult"
assert describe_person({"name": "Bob", "age": 12}) == "Bob is a minor"


# === GUARDS ===

def categorize_number(x: int) -> str:
    """Match with guard conditions."""
    match x:
        case int(n) if n < 0:
            return "Negative"
        case int(n) if n == 0:
            return "Zero"
        case int(n) if n > 0 and n <= 10:
            return "Small positive"
        case int(n):
            return "Large positive"

assert categorize_number(-5) == "Negative"
assert categorize_number(0) == "Zero"
assert categorize_number(5) == "Small positive"
assert categorize_number(100) == "Large positive"


# === PRACTICAL: STATE MACHINE ===

class State(Enum):
    IDLE: str = "idle"
    RUNNING: str = "running"
    PAUSED: str = "paused"
    STOPPED: str = "stopped"

class Player:
    def __init__(self) -> None:
        self.state: State = State.IDLE
    
    def play(self) -> None:
        match self.state:
            case State.IDLE | State.PAUSED:
                self.state = State.RUNNING
            case State.RUNNING:
                pass  # Already running
            case State.STOPPED:
                self.state = State.IDLE
    
    def pause(self) -> None:
        if self.state == State.RUNNING:
            self.state = State.PAUSED
    
    def stop(self) -> None:
        self.state = State.STOPPED

player: Player = Player()
assert player.state == State.IDLE

player.play()
assert player.state == State.RUNNING

player.pause()
assert player.state == State.PAUSED

player.play()
assert player.state == State.RUNNING

player.stop()
assert player.state == State.STOPPED


if __name__ == "__main__":
    print("✓ All enum examples work!")
