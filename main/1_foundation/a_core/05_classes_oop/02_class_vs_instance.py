"""
Class vs Instance Attributes - Lesson 2
========================================

Master the difference between class and instance data.

🎯 Learning Objectives:
  ✓ Understand class attributes (shared data)
  ✓ Understand instance attributes (unique data)
  ✓ Use ClassVar type hint correctly
  ✓ Know when to use each
  ✓ Modify class data safely

⏱️ Time: 20 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lesson 1 (Basic Classes)
"""

from typing import ClassVar

# ============================================================================
# CHECKPOINT 1: Instance Attributes (From Lesson 1)
# ============================================================================
"""
Instance attributes = data unique to EACH object.

Defined in __init__, accessed via self.

Example: Each dog has its own name and age.
"""

class Dog:
    def __init__(self, name: str, age: int) -> None:
        self.name = name  # Instance attribute
        self.age = age    # Instance attribute


# 🎮 TRY IT: Select and run with Shift+Enter
dog1 = Dog("Buddy", 5)
dog2 = Dog("Max", 3)
dog3 = Dog("Booba", 5)

print(f"dog1.name: {dog1.name}")  # Buddy
print(f"dog2.name: {dog2.name}")  # Max
print(f"dog3.name: {dog3.name}")  # Booba
print(f"Different names? {dog1.name != dog2.name}")  # True


# ============================================================================
# CHECKPOINT 2: What is a Class Attribute?
# ============================================================================
"""
Class attributes = data SHARED by ALL instances.

Defined at class level (not in __init__).

Think: "This belongs to the entire class, not specific dogs."

Example: All dogs are dogs (shared trait).
"""

class Dog:
    species: str = "Canis familiaris"  # Class attribute - shared!
    
    def __init__(self, name: str, age: int) -> None:
        self.name = name      # Instance attribute - unique
        self.age = age        # Instance attribute - unique


# 🎮 TRY IT: Select and run with Shift+Enter
dog1 = Dog("Buddy", 5)
dog2 = Dog("Max", 3)

# Access class attribute (same for both)
print(f"dog1.species: {dog1.species}")       # Canis familiaris
print(f"dog2.species: {dog2.species}")       # Canis familiaris
print(f"Both same species? {dog1.species == dog2.species}")  # True


# ============================================================================
# CHECKPOINT 3: ClassVar - Type Hint for Class Attributes
# ============================================================================
"""
ClassVar = "This attribute belongs to the class, not instances"

It's a TYPE HINT that tools (Pylance, mypy) understand.

Without it, Python can't tell if you meant class or instance attribute.
"""

class Dog:
    species: ClassVar[str] = "Canis familiaris"  # ✅ Explicit: class attribute
    
    def __init__(self, name: str, age: int) -> None:
        self.name: str = name    # Instance attribute
        self.age: int = age      # Instance attribute


# 🎮 TRY IT: Select and run with Shift+Enter
dog1 = Dog("Buddy", 5)

# Type checkers (Pylance) will warn if you do this:
# dog1.species = "Wolf"  # ❌ ERROR: ClassVar cannot be assigned to instance!

# Correct way to change class attribute:
Dog.species = "Canis lupus"  # ✅ OK - modifying class attribute


# ============================================================================
# CHECKPOINT 4: Shared Configuration
# ============================================================================
"""
Class attributes are PERFECT for shared configuration.

Real-world: All API clients use the same base URL, timeout settings, etc.
"""

class APIClient:
    """Multiple clients sharing configuration."""
    
    # Class attributes - same for ALL clients
    base_url: ClassVar[str] = "https://api.example.com"
    timeout: ClassVar[int] = 30
    max_retries: ClassVar[int] = 3
    
    def __init__(self, api_key: str) -> None:
        # Instance attribute - unique per client
        self.api_key: str = api_key


# 🎮 TRY IT: Select and run with Shift+Enter
client1 = APIClient("key-alice-123")
client2 = APIClient("key-bob-456")

# Shared config (class attributes)
print(f"client1 timeout: {client1.timeout}")  # 30
print(f"client2 timeout: {client2.timeout}")  # 30 (same!)

# Unique data (instance attributes)
print(f"client1 key: {client1.api_key}")      # key-alice-123
print(f"client2 key: {client2.api_key}")      # key-bob-456


# ============================================================================
# CHECKPOINT 5: Counting Objects with Class Attributes
# ============================================================================
"""
Class attributes are perfect for COUNTERS.

Each time you create an instance, increment the class counter.
"""

class BankAccount:
    """Bank accounts that count themselves."""
    
    # Class attributes
    bank_name: ClassVar[str] = "Python Bank"
    total_accounts: ClassVar[int] = 0  # Shared counter
    interest_rate: ClassVar[float] = 0.03
    
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        # Instance attributes
        self.owner: str = owner
        self.balance: float = balance
        
        # Increment the shared counter
        BankAccount.total_accounts += 1


# 🎮 TRY IT: Select and run with Shift+Enter
alice = BankAccount("Alice", 1000.0)
print(f"Total accounts: {BankAccount.total_accounts}")  # 1

bob = BankAccount("Bob", 500.0)
print(f"Total accounts: {BankAccount.total_accounts}")  # 2

charlie = BankAccount("Charlie", 750.0)
print(f"Total accounts: {BankAccount.total_accounts}")  # 3


# ============================================================================
# CHECKPOINT 6: Modifying Class Attributes Affects All Instances
# ============================================================================
"""
IMPORTANT: Changing a class attribute changes it for EVERYONE.

This is powerful but dangerous if you're not careful!
"""

class BankAccount:
    bank_name: ClassVar[str] = "Python Bank"
    total_accounts: ClassVar[int] = 0
    interest_rate: ClassVar[float] = 0.03
    
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner: str = owner
        self.balance: float = balance
        BankAccount.total_accounts += 1
    
    def apply_interest(self) -> None:
        """Add interest using CLASS interest_rate."""
        interest = self.balance * BankAccount.interest_rate
        self.balance += interest


# 🎮 TRY IT: Select and run with Shift+Enter
alice = BankAccount("Alice", 1000.0)
bob = BankAccount("Bob", 1000.0)

print(f"Before: Alice=${alice.balance}, Bob=${bob.balance}")  # 1000, 1000

# Change interest rate for EVERYONE
BankAccount.interest_rate = 0.05

alice.apply_interest()
bob.apply_interest()

print(f"After: Alice=${alice.balance}, Bob=${bob.balance}")    # 1050, 1050


# ============================================================================
# CHECKPOINT 7: Class Methods (Preview)
# ============================================================================
"""
@classmethod = method that works on CLASS data, not instance data.

First parameter is `cls` (the class itself), not `self`.

Perfect for modifying shared configuration!
"""

class BankAccount:
    bank_name: ClassVar[str] = "Python Bank"
    total_accounts: ClassVar[int] = 0
    interest_rate: ClassVar[float] = 0.03
    
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner: str = owner
        self.balance: float = balance
        BankAccount.total_accounts += 1
    
    @classmethod
    def set_interest_rate(cls, new_rate: float) -> None:
        """Change interest rate for ALL accounts."""
        cls.interest_rate = new_rate
        print(f"Interest rate changed to {new_rate}")
    
    @classmethod
    def get_total_accounts(cls) -> int:
        """Get total number of accounts created."""
        return cls.total_accounts


# 🎮 TRY IT: Select and run with Shift+Enter
alice = BankAccount("Alice", 1000.0)
bob = BankAccount("Bob", 1000.0)

print(f"Total accounts: {BankAccount.get_total_accounts()}")  # 2

BankAccount.set_interest_rate(0.05)
# Interest rate changed to 0.05


# ============================================================================
# CHECKPOINT 8: Production Example - Settings Manager
# ============================================================================
"""
Real-world: Configuration that all objects share.

Like FastAPI settings (Pydantic v2 `BaseSettings`) or .env variables.
"""

class DatabaseConnection:
    """Manages database connection settings (shared config)."""
    
    # Class attributes - global configuration
    host: ClassVar[str] = "localhost"
    port: ClassVar[int] = 5432
    username: ClassVar[str] = "admin"
    connection_count: ClassVar[int] = 0
    
    def __init__(self, database_name: str) -> None:
        """Each connection targets a different database."""
        self.database_name: str = database_name
        self.is_connected: bool = False
        DatabaseConnection.connection_count += 1
    
    def connect(self) -> str:
        """Connect using shared host/port."""
        self.is_connected = True
        connection_string = f"Server={DatabaseConnection.host}:{DatabaseConnection.port};Database={self.database_name}"
        return connection_string
    
    @classmethod
    def configure_server(cls, host: str, port: int) -> None:
        """Change server settings for ALL connections."""
        cls.host = host
        cls.port = port
        print(f"Server configured: {host}:{port}")
    
    @classmethod
    def get_connection_count(cls) -> int:
        """See how many connections exist."""
        return cls.connection_count


# 🎮 TRY IT: Select these 10 lines and press Shift+Enter
conn1 = DatabaseConnection("users_db")
conn2 = DatabaseConnection("products_db")

print(f"Connection 1: {conn1.connect()}")
# Server=localhost:5432;Database=users_db

print(f"Total connections: {DatabaseConnection.get_connection_count()}")
# 2

# Configure for all
DatabaseConnection.configure_server("prod.example.com", 5433)
# Server configured: prod.example.com:5433

print(f"Connection 2 after config: {conn2.connect()}")
# Server=prod.example.com:5433;Database=products_db


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
Build a School class with:

1. Class attributes:
   - school_name = "Python High"
   - total_students = 0 (counter)

2. Instance attributes:
   - name (student name)
   - grade (A, B, C, etc)

3. Methods:
   - describe() → returns "{name} is a {grade} student"
   - classmethod: change_school_name(new_name)
   - classmethod: get_enrollment() → returns total students

4. Test it:
   student1 = School("Alice", "A")
   student2 = School("Bob", "B")
   print(student1.describe())
   print(School.get_enrollment())
   School.change_school_name("Python Academy")
   print(School.school_name)

Expected:
   Alice is a A student
   2
   Python Academy

💡 TIP: Remember ClassVar for class attributes!
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
Instance Attributes:
  ✓ Defined in __init__ with self.attr
  ✓ Unique to each object
  ✓ Each instance has its own copy

Class Attributes:
  ✓ Defined at class level (no __init__)
  ✓ Shared by ALL instances
  ✓ Change affects everyone
  ✓ Use ClassVar[type] for type hints

When to use each:
  ✓ Instance: data that differs per object (name, age, balance)
  ✓ Class: configuration/counters (shared settings, total count)

Next lesson: Methods - @classmethod, @staticmethod, special methods
"""


# ============================================================================
# This block only runs when you execute: python 02_class_vs_instance.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 02_class_vs_instance.py - Full Demonstration")
    print("=" * 70)
    
    # Demo: Instance vs Class attributes
    print("\n📊 Bank Account Demo (Instance vs Class):")
    alice = BankAccount("Alice", 1000.0)
    bob = BankAccount("Bob", 500.0)
    charlie = BankAccount("Charlie", 750.0)
    
    print(f"Bank: {BankAccount.bank_name}")
    print(f"Total accounts: {BankAccount.get_total_accounts()}")
    BankAccount.set_interest_rate(0.04)
    
    # Demo: Database connections
    print("\n🗄️ Database Connection Demo:")
    db1 = DatabaseConnection("users_db")
    db2 = DatabaseConnection("products_db")
    
    print(f"Connection 1: {db1.connect()}")
    print(f"Connection count: {DatabaseConnection.get_connection_count()}")
