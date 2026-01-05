"""Building Programs - Module 01: File I/O
========================================

Learn file operations and path manipulation:
- pathlib for modern path handling
- Reading and writing files
- Context managers (with statement)
- CSV and JSON file handling
- File operations best practices

Prerequisites: Foundation Layer complete
Time: 1.5-2 hours
"""

import csv
import json
from pathlib import Path
from typing import Any

###1: PATHLIB - MODERN PATH HANDLING

print("PATHLIB - Modern Path Handling")
# Create Path objects (cross-platform!)
current_dir: Path = Path.cwd()
home_dir: Path = Path.home()

print("\nPath objects:")
print(f"  Current directory: {current_dir}")
print(f"  Home directory: {home_dir}")

# Path operations
data_dir: Path = Path("data")
file_path: Path = data_dir / "example.txt"  # Use / operator!

print(f"\n  Combined path: {file_path}")
print(f"  Absolute: {file_path.absolute()}")
print(f"  Parent: {file_path.parent}")
print(f"  Name: {file_path.name}")
print(f"  Suffix: {file_path.suffix}")
print(f"  Stem: {file_path.stem}")

###2: READING AND WRITING TEXT FILES

print("READING AND WRITING TEXT FILES")
# Writing text file
sample_file: Path = Path("sample.txt")

# Using context manager (with statement) - ALWAYS USE THIS!
with sample_file.open("w", encoding="utf-8") as f:
    f.write("Hello, World!\n")
    f.write("This is line 2.\n")
    f.write("This is line 3.\n")

print(f"\nWrote to {sample_file}")

# Reading entire file
content: str = sample_file.read_text(encoding="utf-8")
print(f"Content:\n{content}")

# Reading line by line (memory efficient)
print("Reading lines:")
with sample_file.open("r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        print(f"  Line {i}: {line.strip()}")

# Clean up
sample_file.unlink()  # Delete file

###3: WORKING WITH CSV FILES

print("CSV FILES")
csv_file: Path = Path("data.csv")

# Writing CSV
data: list[dict[str, str | int]] = [
    {"name": "Alice", "age": 30, "city": "NYC"},
    {"name": "Bob", "age": 25, "city": "LA"},
    {"name": "Charlie", "age": 35, "city": "Chicago"},
]

with csv_file.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "age", "city"])
    writer.writeheader()
    writer.writerows(data)

print(f"\nWrote CSV to {csv_file}")

# Reading CSV
with csv_file.open("r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print("CSV contents:")
    for row in reader:
        print(f"  {row}")

csv_file.unlink()

###4: WORKING WITH JSON FILES

print("JSON FILES")
json_file: Path = Path("data.json")

# Writing JSON
config: dict[str, Any] = {
    "app_name": "MyApp",
    "version": "1.0.0",
    "settings": {
        "debug": True,
        "port": 8080,
    },
    "features": ["auth", "api", "admin"],
}

json_file.write_text(json.dumps(config, indent=2), encoding="utf-8")
print(f"\nWrote JSON to {json_file}")

# Reading JSON
loaded_config: dict[str, Any] = json.loads(json_file.read_text(encoding="utf-8"))
print(f"Loaded config: {loaded_config}")

json_file.unlink()

###5: FILE OPERATIONS

print("FILE OPERATIONS")
test_file: Path = Path("test.txt")
test_file.write_text("Test content")

# Check existence
print(f"\nFile exists: {test_file.exists()}")
print(f"Is file: {test_file.is_file()}")
print(f"Is directory: {test_file.is_dir()}")

# Get file info
stat = test_file.stat()
print(f"File size: {stat.st_size} bytes")

test_file.unlink()

# PRACTICAL EXAMPLE: LOG FILE PROCESSOR

print("PRACTICAL EXAMPLE")

def process_log_file(log_path: Path) -> dict[str, int]:
    """Process log file and count error types."""
    error_counts: dict[str, int] = {}

    with log_path.open("r", encoding="utf-8") as f:
        for line in f:
            if "ERROR" in line:
                error_type = line.split(":")[0].strip()
                error_counts[error_type] = error_counts.get(error_type, 0) + 1

    return error_counts


# Create sample log
log_file: Path = Path("app.log")
log_file.write_text("""ERROR: Database connection failed
INFO: Starting application
ERROR: Invalid user input
WARNING: Low memory
ERROR: Database connection failed
""")

errors = process_log_file(log_file)
print(f"\nError counts: {errors}")

log_file.unlink()

# SUMMARY

print("MODULE SUMMARY")
print("""
✅ What you learned:
   1. pathlib for cross-platform path handling
   2. Context managers (with statement)
   3. Reading/writing text files
   4. CSV file operations
   5. JSON file operations
   6. File existence and metadata
📚 Next: 02_error_handling/ - Exception handling!

💡 Pro tips:
   - Always use context managers (with)
   - Use pathlib, not os.path
   - Always specify encoding="utf-8"
   - Use Path.read_text() for small files
   - Use line-by-line for large files
""")


def main() -> None:
    """Main function."""
    print("\n🐍 Building Programs 01: File I/O")

if __name__ == "__main__":
    main()
