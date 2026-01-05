## FastAPI Core - Learning Examples

Learn FastAPI fundamentals through focused examples.

## 📚 Examples

### 1. Basic App (`examples/01_basic_app.py`)
Learn:
- Creating FastAPI application
- Path parameters
- Query parameters
- Auto-generated docs
- Running with uvicorn

```bash
uvicorn examples.01_basic_app:app --reload
```

### 2. Pydantic Models (`examples/02_pydantic_models.py`)
Learn:
- Request/response validation
- Field constraints
- Custom validators
- Enums
- EmailStr and other special types

```bash
uvicorn examples.02_pydantic_models:app --reload
```

### 3. See Full Capstone
For complete production example with:
- Database integration
- Authentication
- Testing
- Docker deployment

See: `../07_capstone_api/`

## 🚀 Quick Start

```bash
# Install FastAPI
pip install "fastapi[all]"

# Run any example
uvicorn examples.01_basic_app:app --reload

# Visit docs
open http://localhost:8000/docs
```

## 💡 Key Concepts

**FastAPI**: Modern web framework for APIs
- Fast performance
- Automatic validation
- Auto-generated documentation
- Type hint based

**Pydantic**: Data validation library
- Automatic type conversion
- Field validation
- Clear error messages

**Uvicorn**: ASGI web server
- Runs FastAPI apps
- Hot reload in development

## 📖 Documentation

- FastAPI Docs: https://fastapi.tiangolo.com/
- Pydantic Docs: https://docs.pydantic.dev/
- Complete Capstone: `../07_capstone_api/GETTING_STARTED.md`

## ✅ Next Steps

1. Run the examples
2. Try the API at /docs
3. Modify and experiment
4. See production capstone for full implementation
