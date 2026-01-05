"""
Design Patterns - Lesson 4
===========================

Master common design patterns: Factory, Singleton, Registry.

🎯 Learning Objectives:
  ✓ Understand Factory pattern (flexible object creation)
  ✓ Understand Singleton pattern (one instance per app)
  ✓ Understand Registry pattern (lookup/plugin systems)
  ✓ Know when to use each
  ✓ See production uses in real frameworks

⏱️ Time: 30 minutes
🎮 Pace: Build → Run → Understand → Try

Prerequisites: Lesson 3 (Modern Methods)
"""

from typing import ClassVar, Dict, Type, Any


# ============================================================================
# CHECKPOINT 1: Factory Pattern - Flexible Object Creation
# ============================================================================
"""
Factory = flexible way to create objects based on conditions.

Instead of:
  if type == "credit_card":
    obj = CreditCard()
  elif type == "paypal":
    obj = PayPal()

Use:
  obj = PaymentFactory.create("credit_card")

Benefits:
  ✓ Encapsulates creation logic
  ✓ Easy to add new types
  ✓ Client doesn't need to know all classes
"""

class PaymentProcessor:
    """Base class for all payment methods."""
    
    def process(self, amount: float) -> bool:
        raise NotImplementedError


class CreditCard(PaymentProcessor):
    def __init__(self, card_number: str):
        self.card_number = card_number
    
    def process(self, amount: float) -> bool:
        print(f"Processing ${amount} via Credit Card {self.card_number[-4:]}")
        return True


class PayPal(PaymentProcessor):
    def __init__(self, email: str):
        self.email = email
    
    def process(self, amount: float) -> bool:
        print(f"Processing ${amount} via PayPal {self.email}")
        return True


class PaymentFactory:
    """Factory: creates appropriate payment processor."""
    
    @staticmethod
    def create(payment_type: str, **kwargs) -> PaymentProcessor:
        """Create payment processor based on type."""
        if payment_type == "credit_card":
            return CreditCard(kwargs.get("card_number"))
        elif payment_type == "paypal":
            return PayPal(kwargs.get("email"))
        else:
            raise ValueError(f"Unknown payment type: {payment_type}")


# 🎮 TRY IT: Select and run with Shift+Enter
processor1 = PaymentFactory.create("credit_card", card_number="1234-5678-9012-3456")
processor2 = PaymentFactory.create("paypal", email="user@example.com")

processor1.process(99.99)
processor2.process(49.99)


# ============================================================================
# CHECKPOINT 2: Class Method Factory Pattern
# ============================================================================
"""
Factory as a @classmethod is more Pythonic.

Often named: from_X, parse_X, create_from_X
"""

class DatabaseConnection:
    """Database connection with multiple creation methods."""
    
    def __init__(self, host: str, port: int, db: str):
        self.host = host
        self.port = port
        self.db = db
    
    @classmethod
    def from_connection_string(cls, conn_str: str) -> "DatabaseConnection":
        """Factory: create from connection string 'host:port:db'."""
        host, port, db = conn_str.split(":")
        return cls(host, int(port), db)
    
    @classmethod
    def from_env(cls, env_var: str) -> "DatabaseConnection":
        """Factory: create from environment variable (simulated)."""
        # In real code: would read os.getenv(env_var)
        return cls("localhost", 5432, "myapp_db")
    
    def __str__(self) -> str:
        return f"DB({self.host}:{self.port}/{self.db})"


# 🎮 TRY IT: Select and run with Shift+Enter
conn1 = DatabaseConnection("localhost", 5432, "myapp_db")
conn2 = DatabaseConnection.from_connection_string("prod.example.com:5432:production_db")
conn3 = DatabaseConnection.from_env("DATABASE_URL")

print(f"conn1: {conn1}")  # DB(localhost:5432/myapp_db)
print(f"conn2: {conn2}")  # DB(prod.example.com:5432/production_db)
print(f"conn3: {conn3}")  # DB(localhost:5432/myapp_db)


# ============================================================================
# CHECKPOINT 3: Singleton Pattern - One Instance Per Application
# ============================================================================
"""
Singleton = only ONE instance of a class exists.

Use cases:
  ✓ Database connections (one pool for entire app)
  ✓ Configuration managers (one settings object)
  ✓ Loggers (one logger instance)
  ✓ Cache managers

Pattern: Store instance in class variable, check before creating.
"""

class DatabasePool:
    """Singleton: only one database connection pool."""
    
    _instance: ClassVar["DatabasePool | None"] = None
    
    def __init__(self, host: str, port: int):
        if DatabasePool._instance is not None:
            raise RuntimeError("DatabasePool is a Singleton! Use get_instance()")
        self.host = host
        self.port = port
        self.connections: list = []
    
    @classmethod
    def get_instance(cls) -> "DatabasePool":
        """Get the singleton instance."""
        if cls._instance is None:
            cls._instance = cls("localhost", 5432)
        return cls._instance


# 🎮 TRY IT: Select and run with Shift+Enter
pool1 = DatabasePool.get_instance()
pool2 = DatabasePool.get_instance()

print(f"pool1 is pool2? {pool1 is pool2}")  # True (same object!)
print(f"pool1 host: {pool1.host}")  # localhost

# This would fail:
# pool3 = DatabasePool("other", 1234)  # ❌ RuntimeError


# ============================================================================
# CHECKPOINT 4: Singleton Decorator Pattern
# ============================================================================
"""
Decorator approach: cleaner and more Pythonic.

Decorator wraps the class and manages the single instance.
"""

def singleton(cls):
    """Decorator: makes a class a Singleton."""
    instances = {}
    
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    
    return get_instance


@singleton
class Logger:
    """Singleton logger using decorator."""
    
    def __init__(self, name: str = "app"):
        self.name = name
        self.messages = []
    
    def log(self, message: str) -> None:
        """Log a message."""
        self.messages.append(message)
        print(f"[{self.name}] {message}")


# 🎮 TRY IT: Select and run with Shift+Enter
logger1 = Logger()
logger2 = Logger()

print(f"logger1 is logger2? {logger1 is logger2}")  # True (singleton!)

logger1.log("Application started")
logger2.log("Database connected")

print(f"Total messages: {len(logger1.messages)}")  # 2 (shared!)


# ============================================================================
# CHECKPOINT 5: Registry Pattern - Lookup/Plugin Systems
# ============================================================================
"""
Registry = central lookup system for objects.

Use cases:
    ✓ Plugin systems (register handlers, processors)
    ✓ Command handlers (map command names to functions)
    ✓ Serializers (map types to serializers)
    ✓ FastAPI routers and event hooks

Pattern: Maintain a dictionary, register/lookup by key.
"""

class FormatterRegistry:
    """Registry: lookup formatters by data type."""
    
    _formatters: ClassVar[Dict[str, callable]] = {}
    
    @classmethod
    def register(cls, data_type: str, formatter: callable) -> None:
        """Register a formatter for a type."""
        cls._formatters[data_type] = formatter
        print(f"Registered formatter for {data_type}")
    
    @classmethod
    def get(cls, data_type: str) -> callable:
        """Get formatter for a type."""
        if data_type not in cls._formatters:
            raise ValueError(f"No formatter for {data_type}")
        return cls._formatters[data_type]
    
    @classmethod
    def format(cls, data_type: str, value: Any) -> str:
        """Format value using registered formatter."""
        formatter = cls.get(data_type)
        return formatter(value)


# Define formatters
def format_currency(value: float) -> str:
    return f"${value:,.2f}"

def format_percentage(value: float) -> str:
    return f"{value:.1f}%"

def format_date(value: str) -> str:
    return f"Date: {value}"


# Register them
FormatterRegistry.register("currency", format_currency)
FormatterRegistry.register("percentage", format_percentage)
FormatterRegistry.register("date", format_date)

# 🎮 TRY IT: Select and run with Shift+Enter
print(FormatterRegistry.format("currency", 1234.5))      # $1,234.50
print(FormatterRegistry.format("percentage", 87.5))      # 87.5%
print(FormatterRegistry.format("date", "2025-12-12"))    # Date: 2025-12-12


# ============================================================================
# CHECKPOINT 6: Registry with Decorator
# ============================================================================
"""
Decorator approach: handlers register themselves automatically.

Clean and Pythonic!
"""

class CommandRegistry:
    """Registry for command handlers."""
    
    _handlers: ClassVar[Dict[str, callable]] = {}
    
    @classmethod
    def register(cls, command_name: str):
        """Decorator: register a command handler."""
        def decorator(func):
            cls._handlers[command_name] = func
            print(f"Registered command: {command_name}")
            return func
        return decorator
    
    @classmethod
    def execute(cls, command: str, *args, **kwargs) -> Any:
        """Execute a registered command."""
        if command not in cls._handlers:
            raise ValueError(f"Unknown command: {command}")
        return cls._handlers[command](*args, **kwargs)


# Register handlers using decorator
@CommandRegistry.register("greet")
def greet(name: str) -> str:
    return f"Hello, {name}!"

@CommandRegistry.register("goodbye")
def goodbye(name: str) -> str:
    return f"Goodbye, {name}!"

@CommandRegistry.register("add")
def add(a: int, b: int) -> int:
    return a + b


# 🎮 TRY IT: Select and run with Shift+Enter
print(CommandRegistry.execute("greet", "Alice"))        # Hello, Alice!
print(CommandRegistry.execute("goodbye", "Bob"))        # Goodbye, Bob!
print(CommandRegistry.execute("add", 5, 3))             # 8


# ============================================================================
# CHECKPOINT 7: Production Example - Plugin System
# ============================================================================
"""
Real-world: plugin system for data exporters.

Plugins register themselves. Core code uses registry to export.
"""

class DataExporter:
    """Base class for exporters."""
    
    def export(self, data: list) -> str:
        raise NotImplementedError


class CSVExporter(DataExporter):
    """CSV exporter plugin."""
    
    def export(self, data: list) -> str:
        return ",".join(str(item) for item in data)


class JSONExporter(DataExporter):
    """JSON exporter plugin."""
    
    def export(self, data: list) -> str:
        import json
        return json.dumps(data)


class ExporterRegistry:
    """Registry: manages exporter plugins."""
    
    _exporters: ClassVar[Dict[str, Type[DataExporter]]] = {}
    
    @classmethod
    def register(cls, format_name: str, exporter_class: Type[DataExporter]) -> None:
        """Register an exporter."""
        cls._exporters[format_name] = exporter_class
    
    @classmethod
    def export(cls, format_name: str, data: list) -> str:
        """Export data using registered exporter."""
        if format_name not in cls._exporters:
            raise ValueError(f"Unknown format: {format_name}")
        exporter = cls._exporters[format_name]()
        return exporter.export(data)


# Register plugins
ExporterRegistry.register("csv", CSVExporter)
ExporterRegistry.register("json", JSONExporter)

# 🎮 TRY IT: Select and run with Shift+Enter
data = [1, 2, 3, 4, 5]

csv_result = ExporterRegistry.export("csv", data)
print(f"CSV: {csv_result}")  # 1,2,3,4,5

json_result = ExporterRegistry.export("json", data)
print(f"JSON: {json_result}")  # [1, 2, 3, 4, 5]


# ============================================================================
# 🎯 CHALLENGE: Try It Yourself
# ============================================================================
"""
Build a notification system with three patterns:

1. FACTORY: NotificationFactory.create(type, **kwargs)
   - Types: "email", "sms", "slack"
   - Each has required kwargs (email → to_email, sms → phone, slack → webhook)

2. SINGLETON: NotificationLogger (one instance for whole app)
   - Tracks all notifications sent
   - Method: log_notification(type, recipient, message)
   - Method: get_history() → list of all notifications

3. REGISTRY: NotificationHandler registry with decorator
   - Register handlers for different types
   - Example: handlers for "error", "warning", "info"
   - Execute: NotificationRegistry.execute(level, message)

4. Test it:
   notifier = NotificationFactory.create("email", to_email="user@example.com")
   notifier.send("Hello!")
   
   logger = NotificationLogger()
   logger.log_notification("email", "user@example.com", "Hello!")
   
   NotificationRegistry.execute("error", "Database connection failed")

💡 TIP: Use all three patterns together!
"""


# ============================================================================
# 📚 KEY TAKEAWAYS
# ============================================================================
"""
FACTORY PATTERN:
    ✓ Flexible object creation based on parameters
    ✓ @classmethod from_X methods
    ✓ Hides complexity of initialization
    ✓ Easy to add new types
    ✓ Used in: FastAPI dependency injection, Pydantic model factories

SINGLETON PATTERN:
    ✓ One instance per application
    ✓ Use get_instance() class method
    ✓ Or use @singleton decorator
    ✓ Perfect for: database pools, loggers, configuration
    ✓ Used in: application-wide connection pools, Redis-backed caches, logging

REGISTRY PATTERN:
    ✓ Central lookup system
    ✓ @classmethod register() and get()
    ✓ Often with @register decorator
    ✓ Perfect for: plugins, handlers, serializers
    ✓ Used in: FastAPI routers, plugin systems, pytest fixtures

PRODUCTION FRAMEWORKS:
    ✓ FastAPI: APIRouter, dependency injection, and event hooks
    ✓ Pydantic v2: validation, settings, and model parsing
    ✓ SQLAlchemy 2.0: sessionmaker, Engine, and connection pooling
    ✓ Redis: caching and lightweight pub/sub
    ✓ RabbitMQ / FastStream: background messaging and streaming

Next lesson: State Management & Advanced Patterns
"""


# ============================================================================
# This block only runs when you execute: python 04_patterns.py
# ============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("RUNNING 04_patterns.py - Design Patterns Demonstration")
    print("=" * 70)
    
    # Demo: Factory
    print("\n🏭 Factory Pattern Demo:")
    processor1 = PaymentFactory.create("credit_card", card_number="1234-5678-9012-3456")
    processor2 = PaymentFactory.create("paypal", email="user@example.com")
    processor1.process(99.99)
    processor2.process(49.99)
    
    # Demo: Singleton
    print("\n🔒 Singleton Pattern Demo:")
    logger1 = Logger()
    logger2 = Logger()
    print(f"logger1 is logger2? {logger1 is logger2}")
    logger1.log("Message 1")
    logger2.log("Message 2")
    print(f"Messages: {logger1.messages}")
    
    # Demo: Registry
    print("\n📝 Registry Pattern Demo:")
    print(FormatterRegistry.format("currency", 1234.5))
    print(CommandRegistry.execute("greet", "Alice"))
    print(ExporterRegistry.export("csv", [1, 2, 3]))
