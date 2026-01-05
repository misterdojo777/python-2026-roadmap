# Advanced Bucket: Real-World Python Patterns

**Explore advanced patterns that extend core concepts with practical examples**

Extra examples and patterns for data structures, functions, and classes you already know.

---

## 📚 Topics

| File | Topic | Examples |
|------|-------|----------|
| `06_comprehensions.py` | List/dict/set comps, generators | Filtering, mapping, nesting |
| `07_decorators.py` | Function/class decorators, @wraps | Logging, timing, validation |
| `08_generics_typing.py` | TypeVar, Generic, Protocol | Type-safe generics for APIs |
| `10_enums.py` | Enum patterns, state management | Named constants, structured data |

**Optional**: `09_regex.py` — Regex patterns if needed.

---

## 🎯 What You'll See

### Comprehensions (06)
List/dict/set comprehensions as alternatives to loops. Generator expressions for memory efficiency.  
*Example: `[n for n in range(100) if n % 2 == 0]` instead of loops.*

### Decorators (07)
Wrapping functions to add behavior (logging, timing, caching).  
*Example: `@timer` decorator to measure function execution.*

### Generics & Advanced Typing (08)
Type-safe generic functions and classes. Protocols for structural typing.  
*Example: `Stack[int]` type-safe for integers, `Stack[str]` for strings.*

### Enums (10)
Named constants and state management. Cleaner than magic strings/numbers.  
*Example: `class Status(Enum): PENDING, ACTIVE, DONE` instead of strings.*

---

## ✅ Prerequisites

Complete **Foundation Core (01-05)** first:
- Variables & types
- Data structures
- Control flow
- Functions
- Classes & OOP

---

## 🚀 Run Examples

```bash
# Run any file to see examples
python 06_comprehensions.py
python 07_decorators.py
python 08_generics_typing.py
python 10_enums.py
```

Each file is self-contained with runnable examples. No dependencies.

---

## 📖 Learning Style

All files follow **examples-first** approach:
- Minimal docstrings/explanation
- Focus on **runnable code snippets**
- Side-by-side comparisons (traditional vs advanced)
- Real-world use cases

Read the code, run it, modify it. Learn by doing.
   ```python
   # Before (traditional loop)
   result = []
   for x in items:
       if condition(x):
           result.append(transform(x))

   # After (comprehension)
   result = [transform(x) for x in items if condition(x)]
   ```

3. **Apply to previous code** — go back to Core exercises and refactor with new techniques

4. **Focus on readability** — advanced features should make code clearer, not more complex

---

## 💡 Learning Strategies

### When to Use Advanced Features

**Use comprehensions when**:
- Creating a new collection from an existing one
- The transformation is simple and readable
- NOT when the logic is complex (use loops then!)

**Use decorators when**:
- You have cross-cutting concerns (logging, timing, auth)
- You want to modify function behavior without changing the function
- You need to enforce preconditions/postconditions

**Use generics when**:
- Writing reusable containers or utilities
- You want type safety across different types
- Building libraries or frameworks

**Use regex when**:
- String methods aren't powerful enough
- You need pattern matching (emails, phones, URLs)
- NOT for simple operations (use str methods!)

**Use enums when**:
- You have a fixed set of related constants
- You want type safety for categorical values
- You need to prevent invalid values

### Practice with Real Examples

Don't just read — apply to real problems:
- Refactor Core exercises with comprehensions
- Add logging decorators to previous functions
- Make data structures generic
- Validate email addresses with regex
- Use enums for status codes

---

## 🎓 Completion Checklist

- [ ] **06_comprehensions.py**
  - [ ] Can write list comprehensions
  - [ ] Understand when to use vs loops
  - [ ] Know generator expressions
  - [ ] Completed all exercises

- [ ] **07_decorators.py**
  - [ ] Understand decorator syntax
  - [ ] Can write basic decorators
  - [ ] Know when to use @wraps
  - [ ] Completed all exercises

- [ ] **08_generics_typing.py**
  - [ ] Can use TypeVar and Generic
  - [ ] Understand Protocol
  - [ ] Write type-safe generic code
  - [ ] Completed all exercises

- [ ] **09_regex_strings.py**
  - [ ] Know common string methods
  - [ ] Can write basic regex patterns
  - [ ] Understand when to use regex
  - [ ] Completed all exercises

- [ ] **10_enums_match.py**
  - [ ] Can define and use enums
  - [ ] Understand match/case syntax
  - [ ] Apply pattern matching correctly
  - [ ] Completed all exercises

---

## 🔍 Common Pitfalls & How to Avoid Them

### Pitfall 1: Overly Complex Comprehensions
```python
# TOO COMPLEX — use a loop!
result = [
    complicated_transform(x, y, z)
    for x in list1
    for y in list2
    for z in list3
    if complex_condition(x) and other_condition(y)
]

# BETTER — use a regular loop when logic is complex
result = []
for x in list1:
    for y in list2:
        for z in list3:
            if complex_condition(x) and other_condition(y):
                result.append(complicated_transform(x, y, z))
```

### Pitfall 2: Forgetting @wraps
```python
from functools import wraps

def my_decorator(func):
    @wraps(func)  # Don't forget this!
    def wrapper(*args, **kwargs):
        # decorator logic
        return func(*args, **kwargs)
    return wrapper
```

### Pitfall 3: Overusing Regex
```python
# DON'T use regex for simple tasks:
# ❌ re.search(r"hello", text)
# ✅ "hello" in text

# DO use regex for patterns:
# ✅ re.match(r"\d{3}-\d{2}-\d{4}", ssn)
```

---

## 📖 Key Terminology

| Term | Definition |
|------|------------|
| **Comprehension** | Concise syntax for creating collections from iterables |
| **Generator Expression** | Lazy comprehension that yields values on demand |
| **Decorator** | Function that wraps another function to modify its behavior |
| **Generic** | Code that works with multiple types |
| **TypeVar** | Placeholder for a type in generic code |
| **Protocol** | Structural type (defines what methods/attributes an object has) |
| **Regex** | Pattern matching language for strings |
| **Enum** | Named constants grouped together |
| **Pattern Matching** | Control flow based on structure (match/case) |

---

## 🎯 Real-World Applications

### Comprehensions in Practice
```python
# Data transformation
user_names: list[str] = [user.name for user in users if user.active]

# Config mapping
config: dict[str, int] = {key: int(value) for key, value in env_vars.items()}
```

### Decorators in Practice
```python
@retry(max_attempts=3)
@log_execution
@validate_input
def call_external_api(url: str) -> dict:
    ...
```

### Generics in Practice
```python
from typing import TypeVar, Generic

T = TypeVar('T')

class Stack(Generic[T]):
    def push(self, item: T) -> None: ...
    def pop(self) -> T: ...

int_stack: Stack[int] = Stack()  # Type-safe!
```

### Regex in Practice
```python
# Email validation
email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
if re.match(email_pattern, email):
    ...
```

### Enums in Practice
```python
class Status(Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

# Type-safe, autocomplete-friendly!
order.status = Status.APPROVED
```

---

## 🔗 What's Next?

**Congratulations!** You've completed the Foundation layer. You now have mastery of the Python language.

**Next**: Move to **Layer 2: Building Programs** to learn how to use Python professionally:
- File I/O and pathlib
- Error handling and exceptions
- Testing with pytest
- Code quality (ruff, mypy, git)
- CLI tools and script organization
- Integrated mini project

**Path**: `../../2_building_programs/README.md`

---

## 📝 Tips for Success

1. **Don't use advanced features just because you can** — use them when they improve clarity
2. **Refactor Core code** — apply new techniques to previous exercises
3. **Read others' code** — see how professionals use these features
4. **Build muscle memory** — type comprehensions until they feel natural
5. **Know when NOT to use** — simpler is often better

---

**Ready to elevate your Python?**

```bash
python 06_comprehensions.py
```

🐍 **Master modern Python!**
