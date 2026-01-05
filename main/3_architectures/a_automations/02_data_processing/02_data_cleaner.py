"""
Data Processing 02: The Data Cleaner
====================================

Rarely is raw data perfect. It often has extra spaces, 
inconsistent casing, or nested structures that need flattening.

Concepts:
- String normalization (strip, title, lower)
- Data mapping (transforming one value to another)
- Filtering out empty or "junk" records
- Dictionary comprehensions for transformation
"""

from typing import List, Dict, Any

def clean_record(record: Dict[str, Any]) -> Dict[str, Any]:
    """Applies cleaning rules to a single record."""
    return {
        "id": int(record["id"]),
        "name": record["name"].strip().title(),
        "email": record["email"].strip().lower(),
        "is_active": record.get("status", "").lower() == "active"
    }

def process_batch(data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Cleans a whole list of records and filters out invalid ones."""
    cleaned_data = []
    for raw_rec in data:
        try:
            # Only keep records that have a name and email
            if raw_rec.get("name") and raw_rec.get("email"):
                cleaned_data.append(clean_record(raw_rec))
        except (ValueError, KeyError) as e:
            print(f"Skipping broken record: {raw_rec} | Error: {e}")
            
    return cleaned_data

if __name__ == "__main__":
    raw_users = [
        {"id": "1", "name": "  alice smith ", "email": "ALICE@EMAIL.COM", "status": "Active"},
        {"id": "2", "name": "BOB JONES", "email": "bob@email.com", "status": "pending"},
        {"id": "3", "name": "", "email": "missing@name.com"}, # Should be filtered out
    ]
    
    print("--- Cleaning Data ---")
    clean_users = process_batch(raw_users)
    
    for user in clean_users:
        print(f"User {user['id']}: {user['name']} <{user['email']}> [Active: {user['is_active']}]")

    # CHALLENGE: Add a transformation that formats the 'id' to be a 5-digit 
    # string with leading zeros (e.g., "00001").
