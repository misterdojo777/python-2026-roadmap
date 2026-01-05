"""
Building Programs 07: Data Models (Part 2 - Pydantic Basics)
============================================================

Pydantic is the industry standard for data validation.
Unlike dataclasses, Pydantic enforces types at runtime.

Concepts:
- `BaseModel`
- Runtime type enforcement
- Handling validation errors
- Serialization (`model_dump`)
"""

from pydantic import BaseModel, Field, ValidationError
from typing import List

class Product(BaseModel):
    """
    A Product model with validation.
    If you try to create this with the wrong data types, it will CRASH
    with a helpful error message immediately.
    """
    name: str = Field(..., min_length=2)
    price: float = Field(..., gt=0)
    in_stock: bool = True
    tags: List[str] = []

if __name__ == "__main__":
    # 1. Valid data works perfectly
    try:
        laptop = Product(name="Laptop", price=999.99, tags=["electronics", "work"])
        print(f"✅ Product Created: {laptop.name} (${laptop.price})")
        
        # Serialization: Convert to dict for APIs or JSON
        print(f"Dict export: {laptop.model_dump()}")
        
    except ValidationError as e:
        print(f"❌ This won't run: {e}")

    # 2. INVALID data raises an error
    print("\nAttempting to create product with invalid price...")
    try:
        broken_product = Product(name="Free Phone", price=-10.0)
    except ValidationError as e:
        print(f"✅ Pydantic caught the error! \n{e}")

    # CHALLENGE: Add a 'quantity' field that must be an integer and >= 0.
