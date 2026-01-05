# Classes & OOP

## What You'll Learn

- Define classes as blueprints for objects
- Master __init__ constructors and instance attributes
- Understand class vs instance attributes and class methods
- Use special methods (__str__, __repr__, __eq__, __len__, etc.)
- Implement properties with @property for computed attributes
- Design inheritance hierarchies with super()
- Apply composition over inheritance for flexibility
- Use dataclasses for clean data containers
- Connect OOP to database models and Pydantic
- Build reusable, type-safe abstractions

## Lessons

- **01_basic_classes.py** (8 checkpoints) — Class definition, __init__, attributes, methods
- **02_class_vs_instance.py** (7 checkpoints) — Class variables, @classmethod, @staticmethod, when to use each
- **03_special_methods.py** (8 checkpoints) — __str__, __repr__, __eq__, __len__, operator overloading
- **04_patterns.py** (502 lines) — Factory, Singleton, Registry patterns; production design strategies
- **05_state_management.py** (646 lines) — State enums, connection pooling, caching patterns, SQLAlchemy preview

All lessons use **checkpoint pedagogy**: Shift+Enter to run individual blocks, assertions to verify learning.

## Run

```bash
python 01_basic_classes.py           # Shift+Enter for interactive checkpoints
python 02_class_vs_instance.py
python 03_special_methods.py
python 04_patterns.py                # Production patterns (Factory, Singleton, Registry)
python 05_state_management.py        # Production state management (pooling, caching, async)
```
