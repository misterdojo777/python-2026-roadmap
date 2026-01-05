"""
Automation 01: The File Scout
=============================

The first step in any file automation is understanding what's in your folders.
We use `pathlib`, Python's modern and powerful tool for handling file paths.

Concepts:
- Path objects vs Strings
- Iterating through directories
- Filtering files by extension
- Checking file metadata (size, dates)
"""

from pathlib import Path
from datetime import datetime

path = Path("C:/Users/PolyGreen/Desktop")
print(f"Current Path: {path}")

def scout_directory(target_path: str | Path) -> None:
    """List all files in a directory and show their basic info."""
    path = Path(target_path)
    
    if not path.exists():
        print(f"Error: The path {path} does not exist.")
        return

    print(f"--- Scouting: {path.absolute()} ---")
    
    # .iterdir() lists everything (files and folders)
    for item in path.iterdir():
        if item.is_file():
            # Get basic stats
            stats = item.stat()
            size_kb = stats.st_size / 1024
            mtime = datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M')
            
            print(f"📄 {item.name:<25} | Size: {size_kb:>7.2f} KB | Last Mod: {mtime}")
        elif item.is_dir():
            stats = item.stat()
            size_kb = stats.st_size / 1024
            mtime = datetime.fromtimestamp(stats.st_mtime).strftime('%Y-%m-%d %H:%M')
            print(f"📁 {item.name}/ | Size: {size_kb:>7.2f} KB | Last Mod: {mtime}")
            
    

def find_specific_files(target_path: str | Path, extension: str) -> list[Path]:
    """Find and return all files with a specific extension."""
    path = Path(target_path)
    # .glob() is great for pattern matching
    return list(path.glob(f"*{extension}"))

if __name__ == "__main__":
    # 1. Scout the current directory
    scout_directory("C:/Users/PolyGreen/Desktop")
    
    # # 2. Try to find all python files
    # py_files = find_specific_files("C:\Users\PolyGreen\Desktop", ".py")
    # print(f"\nFound {len(py_files)} Python files in this folder.")
    # for f in py_files:
    #     print(f" - {f.name}")

    # CHALLENGE: Try scouting your Downloads or Desktop folder!
    # scout_directory("~/Downloads")
