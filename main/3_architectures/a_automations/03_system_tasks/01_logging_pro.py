"""
System Tasks 01: Professional Logging
======================================

In the "Digital Age", if it's not logged, it didn't happen! 
Stop using `print()` for automation and start using `logging`.

Concepts:
- Log Levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- Formatting log messages (Timestamps, Level Names)
- Logging to both Console and a File
- Creating a reusable logger setup
"""

import logging
from pathlib import Path

def setup_automation_logger(name: str, log_file: str | Path) -> logging.Logger:
    """Sets up a professional logger for automation scripts."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    # 1. Define the format
    log_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # 2. Console Handler (shows logs in terminal)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(log_format)
    console_handler.setLevel(logging.INFO)
    logger.addHandler(console_handler)
    
    # 3. File Handler (saves logs to disk)
    log_path = Path(log_file)
    log_path.parent.mkdir(exist_ok=True)
    file_handler = logging.FileHandler(log_path)
    file_handler.setFormatter(log_format)
    file_handler.setLevel(logging.DEBUG)
    logger.addHandler(file_handler)
    
    return logger

if __name__ == "__main__":
    # Create the logger
    my_logger = setup_automation_logger("BackupBot", "logs/backup.log")
    
    # Try different levels
    my_logger.debug("Scanning files... (This only shows in the file)")
    my_logger.info("Backup started for 45 files.")
    my_logger.warning("Network connection is slow.")
    my_logger.error("Failed to copy 'secret.txt': Permission Denied.")
    my_logger.critical("DISK IS FULL! Stopping all operations.")

    print("\n✅ Check the 'logs/backup.log' file to see the debug messages!")

    # CHALLENGE: Add the current user's name to the log format.
    # Hint: Check the logging documentation for 'LogRecord attributes'.
