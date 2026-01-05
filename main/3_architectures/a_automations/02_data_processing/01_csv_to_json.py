"""
Data Processing 01: CSV to JSON
===============================

The foundation of ETL (Extract, Transform, Load) is moving data between formats.
We'll start by reading a CSV file and converting it to a JSON list.

Concepts:
- Using the `csv` module's `DictReader`
- Writing JSON with `indent` for readability
- Basic file reading/writing patterns
"""

import csv
import json
from pathlib import Path

def csv_to_json(csv_path: str | Path, json_path: str | Path) -> int:
    """Reads a CSV and writes it as a JSON file."""
    csv_file = Path(csv_path)
    json_file = Path(json_path)
    
    data = []
    
    # 1. EXTRACT: Read from CSV
    with csv_file.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)
            
    # 2. LOAD: Write to JSON
    with json_file.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
        
    return len(data)

if __name__ == "__main__":
    # Create a sample CSV
    sample_csv = Path("users.csv")
    sample_csv.write_text("id,name,email\n1,Alice,alice@example.com\n2,Bob,bob@example.com")
    
    print(f"Converting {sample_csv} to JSON...")
    count = csv_to_json(sample_csv, "users.json")
    
    print(f"Successfully converted {count} records.")
    
    # CHALLENGE: Try to read a CSV that uses a semicolon (;) instead of a comma.
    # Hint: look at the 'delimiter' argument in csv.DictReader.
