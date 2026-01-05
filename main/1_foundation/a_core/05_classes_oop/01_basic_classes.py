"""
Classes Fundamentals - Lesson 1
================================

Learn to create and use classes in Python.

🎯 Learning Objectives:
  ✓ Understand what a class is
  ✓ Create a simple class and instantiate it
  ✓ Use __init__ to set up object state
  ✓ Call methods on objects
  ✓ Build toward BankAccount (production example)

⏱️ Time: 20 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: None (start here!)
"""

# ============================================================================
# CHECKPOINT 1: What is a Class?
# ============================================================================
"""
A class is a BLUEPRINT for creating objects.

Real-world analogy:
  - Cookie cutter (class) → cookies (instances)
  - Blueprint (class) → houses (instances)
  - Recipe (class) → meals (instances)

Think of it as: "Here's the template for how my object should look and behave."
"""

# ============================================================================
# CHECKPOINT 2: Your First Class (Select & Run with Shift+Enter)
# ============================================================================

class Dog:
    """A simple dog class. That's it!"""
    pass


# 🎮 TRY IT: Select these 3 lines and press Shift+Enter
my_dog = Dog()
print(my_dog)
# Output: <__main__.Dog object at 0x...>
# ^ This is your first object! 🎉


# ============================================================================
# CHECKPOINT 3: What Just Happened?
# ============================================================================
"""
Line by line:

  class Dog:           ← Create a blueprint called "Dog"
      pass             ← (empty for now, we'll add stuff)
  
  my_dog = Dog()       ← Create an instance using the blueprint
                          Dog() runs the blueprint, () means "make one"
  
  print(my_dog)        ← Print the object
                          Shows memory address, not very useful yet...

Next: Let's make it useful with attributes!
"""

# ============================================================================
# CHECKPOINT 4: Add Attributes with __init__
# ============================================================================
"""
__init__ (pronounced "dunder init") = initialization method

It runs automatically when you create an object.
Use it to set up the object's starting state.
"""

class Dog:
    """A dog with a name and age."""
    
    def __init__(self, name: str, age: int) -> None:
        """Initialize a dog with name and age.
        
        Args:
            name: The dog's name
            age: The dog's age in years
        """
        self.name = name      # Store name as an attribute
        self.age = age        # Store age as an attribute


# 🎮 TRY IT: Select these 5 lines and press Shift+Enter
dog1 = Dog("Buddy", 5)
dog2 = Dog("Max", 3)

print(dog1.name)  # Buddy
print(dog1.age)   # 5


# ============================================================================
# CHECKPOINT 5: What's `self`?
# ============================================================================
"""
`self` = "this particular object"

When you write:
    dog1 = Dog("Buddy", 5)
    
Inside __init__:
    self = dog1 (specifically this object)
    self.name = "Buddy"  (give THIS dog the name)

When you write:
    dog2 = Dog("Max", 3)
    
Inside __init__:
    self = dog2 (a different object)
    self.name = "Max"  (give THIS dog the name)

Rule: First parameter in methods is ALWAYS `self` (by convention).
"""

# ============================================================================
# CHECKPOINT 6: Add Methods (Object Behavior)
# ============================================================================
"""
Methods = functions inside a class

They let your objects DO things, not just store data.
"""

class Dog:
    """A dog that can bark and get older."""
    
    def __init__(self, name: str, age: int) -> None:
        """Initialize a dog."""
        self.name = name
        self.age = age
    
    def bark(self) -> str:
        """Make the dog bark."""
        return f"{self.name} says: Woof!"
    
    def have_birthday(self) -> None:
        """Age the dog by one year."""
        self.age += 1
        print(f"{self.name} is now {self.age} years old!")


# 🎮 TRY IT: Select these 5 lines and press Shift+Enter
buddy = Dog("Buddy", 5)

print(buddy.bark())           # Buddy says: Woof!
buddy.have_birthday()         # Buddy is now 6 years old!
print(f"Age: {buddy.age}")    # Age: 6


# ============================================================================
# CHECKPOINT 7: Multiple Objects, Separate State
# ============================================================================
"""
Each object is independent.

Changing dog1 does NOT affect dog2.
"""

class Dog:
    """A dog that can bark and get older."""
    
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
    
    def bark(self) -> str:
        return f"{self.name} says: Woof!"
    
    def have_birthday(self) -> None:
        self.age += 1
        print(f"{self.name} is now {self.age} years old!")


# 🎮 TRY IT: Select these 7 lines and press Shift+Enter
buddy = Dog("Buddy", 5)
max_dog = Dog("Max", 3)

buddy.have_birthday()
# Buddy is now 6 years old!

print(f"Buddy's age: {buddy.age}")      # 6
print(f"Max's age: {max_dog.age}")      # 3 (unchanged!)


# ============================================================================
# CHECKPOINT 8: Understanding if __name__ == "__main__"
# ============================================================================
"""
WHY do we use if __name__ == "__main__"?

When you run a file two different ways:

1️⃣  DIRECT EXECUTION (python 01_basic_classes.py):
    - __name__ is set to "__main__"
    - Code inside if __name__ == "__main__": RUNS
    - Use this to test your code

2️⃣  IMPORT AS MODULE (from 01_basic_classes import Dog):
    - __name__ is set to "01_basic_classes" (the module name)
    - Code inside if __name__ == "__main__": SKIPPED
    - Only class definitions are imported
    - Prevents test code from running when someone imports your class

ANALOGY: Like having a "Do not run if I'm being imported" clause.

RESULT: Your class definitions are always available, but your tests
        only run when YOU execute the file directly.

💡 TIP: When using Shift+Enter in the interactive window, this check
       is skipped (the entire code block runs regardless).
"""

# ============================================================================
# CHECKPOINT 9: Production Example - Bank Account
# ============================================================================
"""
Let's build something real: A bank account.

Features:
  ✓ Store owner name and balance
  ✓ Deposit money
  ✓ Withdraw money (with validation)
  ✓ Check balance
"""

class BankAccount:
    """A real bank account with deposits and withdrawals."""
    
    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        """Create a bank account.
        
        Args:
            owner: Account owner's name
            initial_balance: Starting amount (default: $0)
        """
        self.owner = owner
        self.balance = initial_balance
    
    def deposit(self, amount: float) -> str:
        """Deposit money into the account."""
        if amount <= 0:
            return "Deposit must be positive!"
        self.balance += amount
        return f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}"
    
    def withdraw(self, amount: float) -> str:
        """Withdraw money from the account."""
        if amount <= 0:
            return "Withdrawal must be positive!"
        if amount > self.balance:
            return f"Insufficient funds! (Have ${self.balance:.2f})"
        self.balance -= amount
        return f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}"
    
    def check_balance(self) -> str:
        """Display current balance."""
        return f"{self.owner}'s balance: ${self.balance:.2f}"


# 🎮 TRY IT: Select these 15 lines and press Shift+Enter
# Create accounts
alice = BankAccount("Alice", 1000.0)
bob = BankAccount("Bob")  # Starts with $0

print(alice.check_balance())
# Alice's balance: $1000.00

print(alice.deposit(500))
# Deposited $500.00. New balance: $1500.00

print(alice.withdraw(200))
# Withdrew $200.00. New balance: $1300.00

print(bob.deposit(100))
# Deposited $100.00. New balance: $100.00

print(bob.withdraw(150))
# Insufficient funds! (Have $100.00)


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
Build a Student class with:

1. __init__ that takes:
   - name (str)
   - grade (str like "A", "B", "C")
   - gpa (float)

2. Methods:
   - describe() → returns "Alice is a A student with 3.8 GPA"
   - improve_grade() → improves grade one level (A→B, B→C)
   - update_gpa(new_gpa) → sets new GPA

3. Test it:
   student = Student("Alice", "B", 3.5)
   print(student.describe())
   student.improve_grade()
   student.update_gpa(3.8)
   print(student.describe())

Expected output:
   Alice is a B student with 3.5 GPA
   Alice is a A student with 3.8 GPA

💡 TIP: Write the class definition, then select your test code
       and press Shift+Enter to run it!
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
✓ class = blueprint for objects
✓ __init__ = setup method (runs when you create an object)
✓ self = "this object"
✓ methods = functions that objects can do
✓ Each object has its own independent state
✓ Use dot notation to access attributes and call methods
✓ if __name__ == "__main__": = "run this only if file is executed directly"
✓ Shift+Enter = instant code execution while learning

Next lesson: Class vs Instance attributes (class data vs object data)
"""


# ============================================================================
# This block only runs when you execute: python 01_basic_classes.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 01_basic_classes.py - Full Demonstration")
    print("=" * 70)
    
    # Demo: BankAccount
    print("\n📊 Bank Account Demo:")
    alice = BankAccount("Alice", 1000.0)
    print(alice.check_balance())
    print(alice.deposit(500))
    print(alice.withdraw(200))
    
    # Demo: Multiple objects
    print("\n🐕 Multiple Dogs Demo:")
    buddy = Dog("Buddy", 5)
    max_dog = Dog("Max", 3)
    print(buddy.bark())
    print(max_dog.bark())
    buddy.have_birthday()
    print(f"Buddy's age: {buddy.age}, Max's age: {max_dog.age}")
