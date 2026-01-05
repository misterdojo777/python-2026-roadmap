# a_core: Foundation Python

## What You'll Master

- Write production-grade type-safe Python
- Master all core data structures (lists, dicts, sets, tuples)
- Build robust control flow with if/elif/else, loops, and pattern matching
- Design functions with proper parameters, *args, **kwargs, and scoping
- Create classes and understand OOP principles (inheritance, composition)
- Use type hints everywhere—enable Pydantic, mypy, FastAPI
- Handle errors gracefully with try/except patterns

## Lessons

| # | Topic | Checkpoints |
|---|-------|------------|
| 01 | Variables & Types | 7-8 |
| 02 | Data Structures | 8 |
| 03 | Control Flow | 7-8 |
| 04 | Functions | 6-8 |
| 05 | Classes & OOP | — |

## Run

```bash
python 01_variables_types/01_basics.py  # Use Shift+Enter for checkpoints
```

**~6-8 hours intensive.**

### Prediction Practice
Before running code, predict what it will output:
```python
x: list[int] = [1, 2, 3]
y = x
y.append(4)
# What will x be now? Predict before running!
```

### Use the REPL as Your Lab
```bash
python
>>> # Test every confusing concept here
>>> # Break things on purpose to learn
>>> # Use help() and dir() to explore
```

### Connect to Real Use Cases
Ask yourself: "When would I use this in a real program?"

---

## 🧩 Prerequisites

### Before Starting
- ✅ Complete `main/0_setup/` (REPL guide)
- ✅ Python 3.14+ installed and working
- ✅ Terminal/command prompt open
- ✅ Code editor ready

### No Prior Knowledge Required
This is the absolute beginning. If you've never programmed before, start here!

### If You Know Another Language
You can move faster, but don't skip. Python has unique features you need to learn.

---

## 🎓 Completion Checklist

Mark these off as you complete each module:

- [ ] **01_variables_types.py**
  - [ ] Understand type hints
  - [ ] Can declare variables with correct types
  - [ ] Completed all exercises

- [ ] **02_data_structures.py**
  - [ ] Know when to use list vs dict vs set vs tuple
  - [ ] Can manipulate each structure
  - [ ] Completed all exercises

- [ ] **03_control_flow.py**
  - [ ] Comfortable with if/elif/else
  - [ ] Can write for and while loops
  - [ ] Understand match/case statements
  - [ ] Completed all exercises

- [ ] **04_functions.py**
  - [ ] Can define functions with type hints
  - [ ] Understand parameters and scope
  - [ ] Can use *args and **kwargs
  - [ ] Completed all exercises

- [ ] **05_classes_oop.py**
  - [ ] Can create classes and instances
  - [ ] Understand inheritance and composition
  - [ ] Know when to use OOP
  - [ ] Completed all exercises

---

## 🔍 Common Pitfalls & How to Avoid Them

### Pitfall 1: Mutable Default Arguments
```python
# DON'T DO THIS:
def add_item(item: str, items: list[str] = []) -> list[str]:
    items.append(item)
    return items

# DO THIS INSTEAD:
def add_item(item: str, items: list[str] | None = None) -> list[str]:
    if items is None:
        items = []
    items.append(item)
    return items
```
**Covered in**: Module 04 (functions.py)

### Pitfall 2: List vs Tuple Confusion
- **List**: Use when you need to modify (append, remove, change)
- **Tuple**: Use for immutable data (coordinates, RGB colors, function returns)

**Covered in**: Module 02 (data_structures.py)

### Pitfall 3: Forgetting `self` in Methods
```python
class Person:
    def greet(self, name: str) -> str:  # Don't forget self!
        return f"Hello, {name}"
```
**Covered in**: Module 05 (classes_oop.py)

---

## 📖 Key Terminology

| Term | Definition |
|------|------------|
| **Type Hint** | Annotation specifying expected type (`name: str`) |
| **Mutable** | Can be changed after creation (list, dict, set) |
| **Immutable** | Cannot be changed after creation (int, str, tuple) |
| **Iterable** | Object you can loop over (list, dict, str, range, etc.) |
| **Method** | Function defined inside a class |
| **Attribute** | Variable attached to an object |
| **Instance** | Specific object created from a class |
| **Scope** | Where a variable is accessible (local, global) |

---

## 🔗 What's Next?

After completing Core, move to **Advanced Foundation** (b_advanced/):
- Comprehensions for elegant loops
- Decorators for reusable functionality
- Generics for type-safe code
- Regex for text processing
- Enums and pattern matching

**Next**: `../b_advanced/README.md`

---

## 📝 Tips for Success

1. **Don't rush** — Foundation is critical. Spend time here.
2. **Type everything yourself** — muscle memory matters
3. **Use REPL constantly** — it's your learning laboratory
4. **Complete all exercises** — they reinforce concepts
5. **Re-read confusing sections** — repetition builds understanding
6. **Connect concepts** — how does this relate to what I learned before?

---

**Ready to start?**

```bash
python 01_variables_types.py
```

🐍 **Let's build your Python foundation!**
