"""
Automation 03: The Cleaner
==========================

Automation isn't just about moving things — it's about keeping things tidy!
This script finds duplicates and cleans up "junk" files.

Concepts:
- Calculating MD5 hashes to identify identical files
- Working with timestamps and `timedelta`
- Using `unlink()` to delete files
- Identifying "Temporary" file patterns
"""

import hashlib
from pathlib import Path
from datetime import datetime, timedelta

def get_file_hash(path: Path) -> str:
    """Calculate the MD5 hash of a file to check its content."""
    hasher = hashlib.md5()
    # Reading in chunks is memory efficient for large files
    with path.open("rb") as f:
        while chunk := f.read(8192):
            hasher.update(chunk)
    return hasher.hexdigest()

def find_duplicates(target_dir: str | Path) -> list[list[Path]]:
    """Groups duplicate files together based on content."""
    root = Path(target_dir)
    hashes = {} # {hash: [path1, path2]}
    
    for item in root.rglob("*"): # Recursive glob
        if item.is_file():
            h = get_file_hash(item)
            hashes.setdefault(h, []).append(item)
            
    return [paths for paths in hashes.values() if len(paths) > 1]

def remove_old_files(target_dir: str | Path, days: int = 30) -> int:
    """Deletes files older than a certain number of days."""
    root = Path(target_dir)
    cutoff = datetime.now() - timedelta(days=days)
    deleted_count = 0
    
    for item in root.iterdir():
        if item.is_file():
            # Get modification time
            mtime = datetime.fromtimestamp(item.stat().st_mtime)
            if mtime < cutoff:
                print(f"Deleting old file: {item.name} (Mod date: {mtime.date()})")
                item.unlink()
                deleted_count += 1
                
    return deleted_count

if __name__ == "__main__":
    # Setup test sandbox
    sandbox = Path("cleaner_sandbox")
    sandbox.mkdir(exist_ok=True)
    
    # Create duplicates
    (sandbox / "original.txt").write_text("Hello World")
    (sandbox / "duplicate.txt").write_text("Hello World")
    
    # Create an "old" file (simulated by modifying its timestamp is hard, 
    # but we can just explain the concept)
    (sandbox / "temp_file.log").touch()
    
    print("--- Duplicate Check ---")
    dupes = find_duplicates(sandbox)
    for group in dupes:
        print(f"Found duplicates: {[f.name for f in group]}")

    # CLEANUP
    # To keep your system safe, we usually print what WOULD be deleted first.
    # remove_old_files(sandbox, days=7)
    
    # CHALLENGE: Modify get_file_hash to use a different algorithm (like SHA256).
