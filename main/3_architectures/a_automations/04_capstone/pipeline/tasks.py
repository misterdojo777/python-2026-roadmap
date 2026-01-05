"""
Capstone: Automation Tasks
==========================

Individual modular tasks that the pipeline orchestrates.
"""

import shutil
import logging
from pathlib import Path
from datetime import datetime, timedelta

logger = logging.getLogger("Pipeline.Tasks")

def archive_csv_files(input_dir: Path, archive_dir: Path) -> int:
    """Moves all CSV files from input to a date-stamped archive folder."""
    count = 0
    date_str = datetime.now().strftime("%Y-%m-%d")
    target_dir = archive_dir / date_str
    
    for file_path in input_dir.glob("*.csv"):
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.move(str(file_path), str(target_dir / file_path.name))
        logger.info(f"Archived: {file_path.name}")
        count += 1
    return count

def cleanup_old_archives(archive_dir: Path, days: int) -> int:
    """Deletes archived folders older than N days."""
    cutoff = datetime.now() - timedelta(days=days)
    count = 0
    # Simple logic: check top-level folders in archive
    for item in archive_dir.iterdir():
        if item.is_dir():
            try:
                # Expecting YYYY-MM-DD format
                folder_date = datetime.strptime(item.name, "%Y-%m-%d")
                if folder_date < cutoff:
                    shutil.rmtree(item)
                    logger.warning(f"Deleted old archive: {item.name}")
                    count += 1
            except ValueError:
                continue
    return count

def run_system_check(output_dir: Path) -> bool:
    """Simple health check for the pipeline's environment."""
    total, used, free = shutil.disk_usage(output_dir)
    percent_used = (used / total) * 100
    if percent_used > 95:
        logger.critical(f"Disk full ({percent_used:.1f}%). Aborting pipeline.")
        return False
    return True
