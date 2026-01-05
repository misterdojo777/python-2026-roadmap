"""
Modern Methods & Special Methods - Lesson 3
============================================

Master @classmethod, @staticmethod, and magic methods.

🎯 Learning Objectives:
  ✓ Understand @classmethod (operates on class data)
  ✓ Understand @staticmethod (utility functions)
  ✓ Understand special methods (__init__, __str__, __repr__, __eq__)
  ✓ Know when to use each
  ✓ Build toward production patterns

⏱️ Time: 30 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lessons 1-2 (Basic Classes, Class vs Instance)
"""

from typing import ClassVar
from abc import ABC, abstractmethod


# ============================================================================
# CHECKPOINT 1: Instance Methods (Review)
# ============================================================================
"""
Instance methods = operate on INSTANCE data using self.

First parameter is always `self`.
"""

class Dog:
    def __init__(self, name: str) -> None:
        self.name = name
    
    def bark(self) -> str:
        """Instance method - uses self.name."""
        return f"{self.name} says Woof!"


# 🎮 TRY IT: Select and run with Shift+Enter
dog = Dog("Buddy")
print(dog.bark())  # Buddy says Woof!


# ============================================================================
# CHECKPOINT 2: @classmethod - Operate on Class Data
# ============================================================================
"""
@classmethod = method that works on CLASS data, not instance data.

First parameter is `cls` (the class itself), not `self`.

Perfect for:
  ✓ Modifying shared configuration
  ✓ Creating instances in special ways (factory pattern)
  ✓ Accessing class counters
"""

class BankAccount:
    interest_rate: ClassVar[float] = 0.03
    
    def __init__(self, owner: str, balance: float) -> None:
        self.owner = owner
        self.balance = balance
    
    @classmethod
    def set_interest_rate(cls, rate: float) -> None:
        """Class method: modify CLASS data."""
        cls.interest_rate = rate
    
    @classmethod
    def get_interest_rate(cls) -> float:
        """Class method: read CLASS data."""
        return cls.interest_rate


# 🎮 TRY IT: Select and run with Shift+Enter
print(f"Initial rate: {BankAccount.get_interest_rate()}")  # 0.03

BankAccount.set_interest_rate(0.05)  # Change for ALL accounts

print(f"New rate: {BankAccount.get_interest_rate()}")  # 0.05


# ============================================================================
# CHECKPOINT 3: @classmethod Factory Pattern
# ============================================================================
"""
Class methods are PERFECT for factory methods.

Factory = alternative way to create objects with special logic.

Example: Create a BankAccount from a string like "owner:5000"
"""

class BankAccount:
    def __init__(self, owner: str, balance: float) -> None:
        self.owner = owner
        self.balance = balance
    
    @classmethod
    def from_string(cls, account_data: str) -> "BankAccount":
        """Factory: create account from string 'owner:balance'."""
        owner, balance_str = account_data.split(":")
        return cls(owner, float(balance_str))


# 🎮 TRY IT: Select and run with Shift+Enter
account1 = BankAccount("Alice", 1000.0)
account2 = BankAccount.from_string("Bob:500.0")

print(f"{account1.owner}: ${account1.balance}")  # Alice: $1000.0
print(f"{account2.owner}: ${account2.balance}")  # Bob: $500.0


# ============================================================================
# CHECKPOINT 4: @staticmethod - Utility Functions (No Access to Class/Instance)
# ============================================================================
"""
@staticmethod = function inside a class that doesn't need self or cls.

It's a UTILITY FUNCTION grouped with related code.

Perfect for:
  ✓ Helper functions (validation, formatting)
  ✓ Functions that logically belong in the class
  ✓ But don't need instance/class data
"""

class BankAccount:
    def __init__(self, owner: str, balance: float) -> None:
        self.owner = owner
        self.balance = balance
    
    @staticmethod
    def validate_balance(amount: float) -> bool:
        """Static method: helper function, no self/cls needed."""
        return amount >= 0
    
    @staticmethod
    def format_currency(amount: float) -> str:
        """Static method: format money."""
        return f"${amount:,.2f}"


# 🎮 TRY IT: Select and run with Shift+Enter
print(BankAccount.validate_balance(100))       # True
print(BankAccount.validate_balance(-50))       # False

print(BankAccount.format_currency(1234.5))     # $1,234.50
print(BankAccount.format_currency(999999.99))  # $999,999.99


# ============================================================================
# CHECKPOINT 5: Special Methods (__str__ and __repr__)
# ============================================================================
"""
Special methods (magic methods) = dunder methods (double underscore).

__str__ = human-readable string (for print())
__repr__ = developer-friendly representation (for debugging)
"""

class BankAccount:
    def __init__(self, owner: str, balance: float) -> None:
        self.owner = owner
        self.balance = balance
    
    def __str__(self) -> str:
        """What print() shows. Make it PRETTY."""
        return f"Account({self.owner}, ${self.balance:.2f})"
    
    def __repr__(self) -> str:
        """What the console shows. Make it USEFUL for debugging."""
        return f"BankAccount(owner={self.owner!r}, balance={self.balance})"


# 🎮 TRY IT: Select and run with Shift+Enter
account = BankAccount("Alice", 1234.50)

print(account)  # Uses __str__: Account(Alice, $1234.50)
print(repr(account))  # Uses __repr__: BankAccount(owner='Alice', balance=1234.5)


# ============================================================================
# CHECKPOINT 6: Special Methods (__eq__ and __lt__)
# ============================================================================
"""
__eq__ = equality comparison (==)
__lt__ = less than comparison (<)

Let you compare objects naturally.
"""

class BankAccount:
    def __init__(self, owner: str, balance: float) -> None:
        self.owner = owner
        self.balance = balance
    
    def __eq__(self, other: "BankAccount") -> bool:
        """Check if two accounts are equal."""
        if not isinstance(other, BankAccount):
            return False
        return self.owner == other.owner and self.balance == other.balance
    
    def __lt__(self, other: "BankAccount") -> bool:
        """Check if this account has less balance."""
        return self.balance < other.balance


# 🎮 TRY IT: Select and run with Shift+Enter
alice1 = BankAccount("Alice", 1000.0)
alice2 = BankAccount("Alice", 1000.0)
bob = BankAccount("Bob", 500.0)

print(alice1 == alice2)  # True (same owner, same balance)
print(alice1 == bob)     # False (different owners)
print(bob < alice1)      # True (500 < 1000)


# ============================================================================
# CHECKPOINT 7: Special Methods (__len__ and __getitem__)
# ============================================================================
"""
__len__ = len(obj)
__getitem__ = obj[index]

Make your objects behave like sequences.
"""

class BankAccount:
    def __init__(self, owner: str, *transactions: float) -> None:
        self.owner = owner
        self.transactions = list(transactions)
    
    def __len__(self) -> int:
        """Number of transactions."""
        return len(self.transactions)
    
    def __getitem__(self, index: int) -> float:
        """Access transaction by index."""
        return self.transactions[index]


# 🎮 TRY IT: Select and run with Shift+Enter
account = BankAccount("Alice", 100, 200, 150, 50)

print(f"Number of transactions: {len(account)}")  # 4
print(f"First transaction: ${account[0]}")        # $100
print(f"Last transaction: ${account[-1]}")        # $50


# ============================================================================
# CHECKPOINT 8: Complete Example with All Methods
# ============================================================================
"""
Putting it all together: instance, class, static, and special methods.

Real-world: A Product class in an e-commerce system.
"""

class Product:
    """Product in an e-commerce system."""
    
    # Class attribute
    tax_rate: ClassVar[float] = 0.08
    products_created: ClassVar[int] = 0
    
    def __init__(self, name: str, price: float) -> None:
        """Instance method: initialize."""
        self.name = name
        self.price = price
        Product.products_created += 1
    
    def get_total(self) -> float:
        """Instance method: calculate with tax."""
        return self.price * (1 + Product.tax_rate)
    
    @classmethod
    def set_tax_rate(cls, rate: float) -> None:
        """Class method: change tax for all products."""
        cls.tax_rate = rate
    
    @classmethod
    def from_string(cls, data: str) -> "Product":
        """Class method: factory from 'name:price'."""
        name, price = data.split(":")
        return cls(name, float(price))
    
    @staticmethod
    def validate_price(price: float) -> bool:
        """Static method: helper validation."""
        return price > 0
    
    def __str__(self) -> str:
        """Special method: pretty print."""
        return f"{self.name}: ${self.price:.2f} (with tax: ${self.get_total():.2f})"
    
    def __repr__(self) -> str:
        """Special method: debug representation."""
        return f"Product(name={self.name!r}, price={self.price})"
    
    def __eq__(self, other: "Product") -> bool:
        """Special method: equality."""
        return self.name == other.name and self.price == other.price


# 🎮 TRY IT: Select these 15 lines and press Shift+Enter
# Create products
laptop = Product("Laptop", 1000.0)
keyboard = Product.from_string("Keyboard:50")

print(f"Total products created: {Product.products_created}")  # 2

print(f"Laptop: {laptop}")  # Laptop: $1000.00 (with tax: $1080.00)
print(f"Keyboard: {keyboard}")  # Keyboard: $50.00 (with tax: $54.00)

# Change tax rate for all
Product.set_tax_rate(0.10)

print("After tax change:")
print(f"Laptop: {laptop}")  # Laptop: $1000.00 (with tax: $1100.00)

# Validate
print(f"Valid price (50)? {Product.validate_price(50)}")  # True
print(f"Valid price (-50)? {Product.validate_price(-50)}")  # False


# ============================================================================
# CHECKPOINT 9: Hint - Abstract Base Classes (ABC) for Patterns
# ============================================================================
"""
ABC = Abstract Base Class (from abc module)

Used to define INTERFACES that subclasses must implement.

Hint at production patterns:
    ✓ Pydantic v2 models and `BaseSettings` for structured data and configuration
    ✓ FastAPI dependencies and routers for app wiring
    ✓ SQLAlchemy 2.0 ORM uses declarative mappings and the session/engine patterns
"""

class PaymentMethod(ABC):
    """Abstract: all payment methods must have these methods."""
    
    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        """Subclasses MUST implement this."""
        pass
    
    @abstractmethod
    def refund(self, transaction_id: str) -> bool:
        """Subclasses MUST implement this."""
        pass


class CreditCard(PaymentMethod):
    """Concrete implementation."""
    
    def __init__(self, card_number: str) -> None:
        self.card_number = card_number
    
    def process_payment(self, amount: float) -> bool:
        print(f"Processing ${amount} on {self.card_number}")
        return True
    
    def refund(self, transaction_id: str) -> bool:
        print(f"Refunding transaction {transaction_id}")
        return True


# 🎮 TRY IT: Select these 5 lines and press Shift+Enter
# payment = PaymentMethod()  # ❌ ERROR: Can't instantiate abstract class!

card = CreditCard("1234-5678-9012-3456")  # ✅ OK: concrete implementation
card.process_payment(99.99)
card.refund("txn-123")


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
Build a User class for a social media app:

1. Instance methods:
   - __init__(username, email, followers=0)
   - post(content) → returns "username posted: content"

2. Class attributes:
   - total_users = 0 (counter)
   - platform_name = "SocialApp"

3. Class methods:
   - set_platform_name(new_name)
   - get_total_users()
   - from_string(data) → factory "username:email:followers"

4. Static methods:
   - validate_email(email) → check if has "@"

5. Special methods:
   - __str__() → "{username} (@{email})"
   - __eq__() → compare users by username
   - __lt__() → compare by followers count

6. Test it:
   user1 = User("alice", "alice@example.com", 100)
   user2 = User.from_string("bob:bob@example.com:50")
   print(user1)
   print(user1 > user2)  # True (more followers)
   print(User.get_total_users())  # 2

💡 TIP: Use all three method types (@classmethod, @staticmethod, special)
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
Instance Methods:
  ✓ First param: `self`
  ✓ Access instance data
  ✓ Normal: def method(self)

Class Methods:
  ✓ First param: `cls`
  ✓ Decorator: @classmethod
  ✓ Access class data
  ✓ Perfect for: factories, configuration changes

Static Methods:
  ✓ No `self` or `cls`
  ✓ Decorator: @staticmethod
  ✓ Pure utility functions
  ✓ Perfect for: validation, formatting

Special Methods (Magic):
  ✓ __str__() → print(obj)
  ✓ __repr__() → repr(obj)
  ✓ __eq__() → obj == other
  ✓ __lt__() → obj < other
  ✓ __len__() → len(obj)
  ✓ __getitem__() → obj[index]

Production Frameworks:
    ✓ FastAPI: APIRouter, dependency injection, and class-based dependencies
    ✓ Pydantic v2: model validation and `BaseSettings` for configuration
    ✓ SQLAlchemy 2.0: modern ORM patterns (Engine, Session, sessionmaker)
    ✓ Message systems: Redis (cache), RabbitMQ / FastStream for messaging
    ✓ ABC pattern: for defining interfaces and testable contracts

Next lesson: Design Patterns (Singleton, Factory, Registry)
"""


# ============================================================================
# This block only runs when you execute: python 03_methods_special.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 03_methods_special.py - Full Demonstration")
    print("=" * 70)
    
    # Demo: All method types
    print("\n📦 Product Demo (All Method Types):")
    laptop = Product("Laptop", 1000.0)
    keyboard = Product.from_string("Keyboard:50")
    
    print(f"Total products: {Product.products_created}")
    print(f"Laptop: {laptop}")
    print(f"Keyboard: {keyboard}")
    
    Product.set_tax_rate(0.10)
    print("\nAfter tax change to 10%:")
    print(f"Laptop: {laptop}")
    
    # Demo: Comparison
    print("\nComparisons:")
    laptop2 = Product("Laptop", 1000.0)
    print(f"laptop == laptop2? {laptop == laptop2}")
    
    # Demo: Abstract base class
    print("\n💳 Payment Methods Demo:")
    card = CreditCard("1234-5678-9012-3456")
    card.process_payment(99.99)
    card.refund("txn-001")
