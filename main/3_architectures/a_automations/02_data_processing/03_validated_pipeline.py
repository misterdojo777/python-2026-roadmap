"""
Data Processing 03: Validated Pipeline
======================================

In Layer 2 (Module 07), we learned about Pydantic. 
Now, let's use it in a real-world automation pipeline!

Concepts:
- Using Pydantic models for "Extract" validation
- Graceful handling of multiple record failures
- Differentiating between "Transformation" and "Validation"
"""

import json
from pydantic import BaseModel, Field, EmailStr, ValidationError
from typing import List

# 1. Define the Schema (The Contract)
class UserSchema(BaseModel):
    id: int
    name: str = Field(..., min_length=2)
    email: EmailStr # Pydantic validates email format automatically!
    age: int = Field(..., ge=0, le=120)

def run_validated_pipeline(json_data: str) -> List[UserSchema]:
    """Parses a JSON string and validates every record."""
    raw_list = json.loads(json_data)
    valid_records = []
    
    print(f"--- Processing {len(raw_list)} records ---")
    
    for idx, raw_item in enumerate(raw_list):
        try:
            # Pydantic validates the whole dictionary at once
            user = UserSchema(**raw_item)
            valid_records.append(user)
        except ValidationError as e:
            print(f"❌ Record {idx} failed validation: {e.errors()[0]['msg']}")
            
    return valid_records

if __name__ == "__main__":
    # Sample data with some errors
    bad_data = """
    [
        {"id": 1, "name": "Alice", "email": "alice@example.com", "age": 25},
        {"id": 2, "name": "B", "email": "wrong-email", "age": -5},
        {"id": 3, "name": "Charlie", "email": "charlie@example.com", "age": 35}
    ]
    """
    
    successful_users = run_validated_pipeline(bad_data)
    
    print(f"\nSuccessfully processed {len(successful_users)} valid users.")
    for user in successful_users:
        print(f" - {user.name} ({user.email})")

    # CHALLENGE: Add a custom validator to UserSchema that ensures 'name' 
    # does not contain any numbers.
