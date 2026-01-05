"""
FastAPI Basics - Example 1
==========================

Create your first FastAPI application.

Run:
    uvicorn examples.01_basic_app:app --reload

Visit:
    - API: http://localhost:8000
    - Docs: http://localhost:8000/docs
    - ReDoc: http://localhost:8000/redoc
"""

from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="My First API",
    description="Learning FastAPI basics",
    version="1.0.0",
)


@app.get("/")
def read_root() -> dict[str, str]:
    """
    Root endpoint - returns welcome message.

    Returns:
        Welcome message dictionary
    """
    return {"message": "Hello World", "status": "running"}


@app.get("/health")
def health_check() -> dict[str, str]:
    """
    Health check endpoint.

    Used by load balancers and monitoring systems.

    Returns:
        Health status
    """
    return {"status": "healthy"}


@app.get("/items/{item_id}")
def read_item(item_id: int) -> dict[str, int]:
    """
    Path parameter example.

    Args:
        item_id: Item ID from URL path

    Returns:
        Item data

    FastAPI automatically:
    - Validates item_id is an integer
    - Returns 422 if validation fails
    - Documents in OpenAPI schema
    """
    return {"item_id": item_id}


@app.get("/users/{user_id}/items/{item_id}")
def read_user_item(user_id: int, item_id: int) -> dict:
    """Multiple path parameters."""
    return {"user_id": user_id, "item_id": item_id}


# Query parameters
@app.get("/items/")
def list_items(skip: int = 0, limit: int = 10) -> dict:
    """
    Query parameters with defaults.

    URL: /items/?skip=0&limit=10

    Args:
        skip: Number of items to skip (default: 0)
        limit: Maximum items to return (default: 10)

    Returns:
        Pagination info
    """
    return {"skip": skip, "limit": limit}


if __name__ == "__main__":
    import uvicorn

    # Run with: python 01_basic_app.py
    uvicorn.run(app, host="0.0.0.0", port=8000)
