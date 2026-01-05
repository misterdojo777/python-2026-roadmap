# Module 01: File Management Automation 📂

Master the art of automating your local filesystem. This module takes you from basic path manipulation to building a professional-grade file organization service.

## 🚀 Learning Path

Follow the files in order to build your skills progressively:

1.  **`01_file_scout.py`**: Learn `pathlib` basics. How to list, filter, and inspect files without changing anything.
2.  **`02_the_sorter.py`**: Your first active automation. Organize files into folders by their type (Images, Code, etc.).
3.  **`03_the_cleaner.py`**: Deep dive into file contents. Use MD5 hashing to find duplicates and logic to remove old files.
4.  **`04_file_service.py`**: The production standard. Learn how to wrap your logic in an Object-Oriented structure with logging and "Dry Run" safety.

## 📊 Automation Workflow

```mermaid
graph TD
    A[Target Directory] --> B{File Scout}
    B -->|Find Files| C[The Sorter]
    B -->|Check Content| D[The Cleaner]
    C -->|Move to| E[Categorized Folders]
    D -->|Identify| F[Duplicates & Old Files]
    F -->|Action| G[Delete / Archive]
    
    subgraph "Production Service"
    H[File Management Service]
    H --> B
    H --> C
    H --> D
    end
```

## 🛠️ Key Concepts Taught

- **Modern Paths**: Using `pathlib.Path` instead of legacy `os.path`.
- **Safe Operations**: Using `mkdir(exist_ok=True)` and `shutil.move()`.
- **Content Integrity**: Using `hashlib` for checksums.
- **Defensive Coding**: Implementing a `dry_run` flag to prevent accidental data loss.
- **Professionalism**: Using `logging` instead of `print()`.

## 🎯 Challenges

Check the bottom of each file for a "Challenge" task to test your knowledge!
