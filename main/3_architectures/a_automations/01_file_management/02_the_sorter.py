"""
Automation 02: The Sorter
=========================

Now that we can find files, let's move them! 
This script organizes files into folders based on their extensions.

Concepts:
- Creating directories safely (`mkdir(exist_ok=True)`)
- Moving files with `rename()`
- Using dictionaries for configuration
- Mapping extensions to categories
"""

import shutil
from pathlib import Path

# Mapping of folder names to sets of file extensions
CATEGORIES = {
    "Documents": {".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv", ".md"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".psd", ".tiff", ".bmp", ".pur"},
    "Videos": {".mp4", ".mov", ".avi", ".mkv", ".wmv"},
    "Music": {".mp3", ".wav", ".flac", ".midi", ".xml"},
    "Code": {".py", ".js", ".html", ".css", ".json", ".ipynb", ".yml"},
    "3D": {".blend", ".3ds", ".max", ".ma", ".mb", ".sbs", ".fbx", ".obj"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z", ".exe", ".msi", ".lnk"},
}

def organize_by_type(target_dir: str | Path) -> None:
    """Organizes files in the target directory by their type."""
    root = Path(target_dir)
    
    # Iterate over files in the root directory only
    for item in root.iterdir():
        if not item.is_file():
            continue
            
        # Determine the category
        file_ext = item.suffix.lower()
        category = "Others"
        
        for name, extensions in CATEGORIES.items():
            if file_ext in extensions:
                category = name
                break
        
        # Create category folder and move the file
        try:
            parent_folder = root / "cleanroom"
            parent_folder.mkdir(exist_ok=True)
        except Exception as e:
            print(f"Error creating cleanroom folder: {e}")
            return
        try:
            target_folder = parent_folder / category
            target_folder.mkdir(exist_ok=True)
        except Exception as e:
            print(f"Error creating category folder '{category}': {e}")
            return
        
        # Moving the file
        dest_path = target_folder / item.name
        
        # We use shutil.move for safer cross-filesystem movement
        print(f"Moving: {item.name} -> {category}/")
        shutil.move(str(item), str(dest_path))

if __name__ == "__main__":
    # WARNING: This will move files. 
    # Create a 'test_folder' first to try it out safely!
    test_dir = Path("test_sandbox")
    test_dir.mkdir(exist_ok=True)
    
    # Create some dummy files for demonstration
    (test_dir / "vacation.jpg").touch()
    (test_dir / "notes.txt").touch()
    (test_dir / "script.py").touch()
    (test_dir / "data.csv").touch()
    
    print(f"Created dummy files in '{test_dir}'")
    
    organize_by_type(test_dir)
    
    print("\nOrganization complete! Check the 'test_sandbox' folder.")
    # CHALLENGE: Add a 'Videos' category to the CATEGORIES dictionary.
