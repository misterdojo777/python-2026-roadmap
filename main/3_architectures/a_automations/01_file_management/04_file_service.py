"""
Automation 04: The Production File Service
==========================================

This is the "Boss Level" implementation. 
We combine everything into a reusable Class structure that behaves like
professional software.

Features:
- **OOP Structure**: Encapsulated logic in a class
- **Dry Run Mode**: Preview changes without affecting files
- **Logging**: Proper tracking instead of simple prints
- **Robust Error Handling**: Handles permissions and missing files gracefully
- **Summary Reports**: Returns statistics about what was done
"""

import logging
import shutil
from pathlib import Path

# Setup professional logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class FileManagementService:
    """A professional service to manage and organize local files."""
    
    CATEGORIES = {
        "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
        "Documents": {".pdf", ".docx", ".txt", ".xlsx", ".csv"},
        "Code": {".py", ".js", ".html", ".css", ".sql", ".sh"},
        "Archives": {".zip", ".tar", ".gz", ".7z"}
    }

    def __init__(self, target_dir: str | Path, dry_run: bool = True):
        self.root = Path(target_dir)
        self.dry_run = dry_run
        self.stats = {"moved": 0, "deleted": 0, "errors": 0}
        
        if not self.root.exists():
            raise FileNotFoundError(f"Directory not found: {self.root}")

    def _get_category(self, extension: str) -> str:
        """Helper to find category based on extension."""
        for category, extensions in self.CATEGORIES.items():
            if extension.lower() in extensions:
                return category
        return "Others"

    def run_cleanup(self, days: int = 30):
        """Removes old files from the root directory."""
        logger.info(f"Starting cleanup in {self.root} (Age > {days} days)")
        
        # logic...
        # For brevity in this lesson, we focus on the structure

    def organize_files(self):
        """Moves files into categorized subfolders."""
        logger.info(f"Starting organization in {self.root}")
        
        for item in self.root.iterdir():
            if not item.is_file() or item.name.startswith('.'):
                continue
                
            category = self._get_category(item.suffix)
            dest_dir = self.root / category
            
            if self.dry_run:
                logger.info(f"[DRY RUN] Would move {item.name} to {category}/")
                self.stats["moved"] += 1
            else:
                try:
                    dest_dir.mkdir(exist_ok=True)
                    shutil.move(str(item), str(dest_dir / item.name))
                    self.stats["moved"] += 1
                except Exception as e:
                    logger.error(f"Failed to move {item.name}: {e}")
                    self.stats["errors"] += 1

    def get_report(self) -> str:
        """Returns a summary of the operations performed."""
        status = "PREVIEW (Dry Run)" if self.dry_run else "LIVE"
        return f"""
        --- File Management Report ({status}) ---
        Files Organized: {self.stats['moved']}
        Files Cleaned:   {self.stats['deleted']}
        Errors Found:    {self.stats['errors']}
        ------------------------------------------
        """

if __name__ == "__main__":
    # Example usage in a script
    try:
        # 1. Initialize the service in Dry Run mode first!
        service = FileManagementService("./test_sandbox", dry_run=True)
        
        # 2. Execute operations
        service.organize_files()
        
        # 3. Print the report
        print(service.get_report())
        
    except Exception as e:
        logger.critical(f"Service failed to start: {e}")

# FINAL CHALLENGE: Implement the 'run_cleanup' method in this class 
# using the logic you learned in file 03.
