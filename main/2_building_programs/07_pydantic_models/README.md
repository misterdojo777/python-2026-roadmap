# Module 07: Pydantic & Data Models 🛡️

In this module, you'll learn how to move from messy, untyped data to **type-safe, production-ready models**. 

Data validation is the most important part of building reliable automations. If you don't validate your input, your scripts will fail in unpredictable ways.

## 🚀 Learning Path

1.  **`01_dataclasses.py`**: Learn the standard library's `dataclass` for internal data structures.
2.  **`02_pydantic_basics.py`**: Learn `BaseModel` and how to enforce types and constraints at runtime.
3.  **`03_pydantic_config.py`**: Use `BaseSettings` to manage application configuration and environment variables safely.

## 📊 The "Harvest" Workflow

```mermaid
graph LR
    A[Raw Data / JSON] --> B{Pydantic Model}
    B -->|Validation Error| C[Safe Error Handling]
    B -->|Success| D[Internal Logic / Dataclass]
    D --> E[Database / File Output]
```

## 🛠️ Why Pydantic?

| Feature | Dataclass | Pydantic |
|---------|-----------|----------|
| Easy Syntax | ✅ | ✅ |
| Type Enforcement | ❌ (Hints only) | ✅ (Runtime) |
| Complex Constraints | ❌ | ✅ (Field, gt, min_len) |
| JSON Serialization | ⚠️ (Manual) | ✅ (model_dump) |
| Env Var Loading | ❌ | ✅ (BaseSettings) |

## 🎯 Challenges

Don't forget to check the "CHALLENGE" sections at the bottom of each file!
