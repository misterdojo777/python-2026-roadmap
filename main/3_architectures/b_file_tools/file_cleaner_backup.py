"""
File Cleaner: Advanced File Cleaning Tool
=====================================

Selective file cleanup with interactive menu or automated workflows.

Features:
- Remove old files by date
- Delete empty folders
- Clean temporary/cache files
- Identify and remove large files
- Clean log files
- Clean download folder
- Remove thumbnail caches
- Recursive duplicate detection
- Automated workflows via JSON
- Dry-run mode with detailed logging

Usage:
    python file_cleaner.py "C:\\Path\\To\\Folder"
    python file_cleaner.py "C:\\Path\\To\\Folder" --workflow cleanup.json
    python file_cleaner.py "C:\\Path\\To\\Folder" --recursive --dry-run
"""

import argparse
import hashlib
import json
import logging
import shutil
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

try:
    from pydantic import BaseModel, Field, field_validator
    PYDANTIC_AVAILABLE = True
except ImportError:
    PYDANTIC_AVAILABLE = False
    Field = None
    field_validator = None

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)


# ==================== Configuration Models ====================

if PYDANTIC_AVAILABLE:
    class CleanerConfig(BaseModel):
        """Global configuration for file cleaner."""
        dry_run: bool = True
        recursive: bool = False
        confirm_required: bool = True
        log_dir: Path = Path("logs")

    class OperationConfig(BaseModel):
        """Configuration for a single cleaning operation."""
        operation_type: str
        directory: str = "."
        days: int | None = None
        extensions: list[str] = []
        patterns: list[str] = []
        size_mb: int | None = None
        recursive: bool | None = None

    class WorkflowConfig(BaseModel):
        """Complete workflow configuration."""
        description: str = ""
        dry_run: bool = True
        recursive: bool = False
        operations: list[OperationConfig] = []
else:
    class CleanerConfig:
        """Fallback CleanerConfig without Pydantic validation."""
        def __init__(
            self,
            dry_run: bool = True,
            recursive: bool = False,
            confirm_required: bool = True,
            log_dir: Path = Path("logs")
        ):
            self.dry_run = dry_run
            self.recursive = recursive
            self.confirm_required = confirm_required
            self.log_dir = log_dir

    class OperationConfig:
        """Fallback OperationConfig without Pydantic validation."""
        def __init__(
            self,
            operation_type: str,
            directory: str = ".",
            days: int | None = None,
            extensions: list[str] | None = None,
            patterns: list[str] | None = None,
            size_mb: int | None = None,
            recursive: bool | None = None
        ):
            self.operation_type = operation_type
            self.directory = directory
            self.days = days
            self.extensions = extensions or []
            self.patterns = patterns or []
            self.size_mb = size_mb
            self.recursive = recursive

    class WorkflowConfig:
        """Fallback WorkflowConfig without Pydantic validation."""
        def __init__(
            self,
            description: str = "",
            dry_run: bool = True,
            recursive: bool = False,
            operations: list[OperationConfig] | None = None
        ):
            self.description = description
            self.dry_run = dry_run
            self.recursive = recursive
            self.operations = operations or []

    logger.info("⚠️  Pydantic not available - using fallback configuration without validation")


# ==================== Default Configuration ====================

THUMBNAIL_PATTERNS = [
    ".thumb", ".preview", ".DS_Store",
    "Thumbs.db", ".sdb", ".db",
    ".cache", ".thumbnail"
]

TEMPORARY_PATTERNS = [
    ".tmp", ".cache", "~*", ".bak",
    ".temp", ".swp", ".part",
    ".crdownload", ".filepart"
]

DOWNLOAD_PATTERNS = [
    ".crdownload", ".part", ".download",
    ".partial", ".utpart"
]

PRESERVED_FOLDERS = [
    ".git", ".svn", ".hg",
    "__pycache__", "node_modules",
    ".venv", "venv", "env"
]


# ==================== File Cleaner Class ====================

class FileCleaner:
    """Professional file cleaning service."""

    def __init__(self, target_dir: Path, config: CleanerConfig):
        self.root = Path(target_dir).resolve()
        self.config = config
        self.stats = {
            "files_deleted": 0,
            "folders_deleted": 0,
            "space_freed_mb": 0.0,
            "errors": 0
        }
        self.operations = []

        if not self.root.exists():
            raise FileNotFoundError(f"Target directory not found: {self.root}")

        self.log_dir = self.root / self.config.log_dir
        self.log_dir.mkdir(parents=True, exist_ok=True)

    def _log_operation(self, operation: str, details: dict[str, Any]) -> None:
        """Record an operation for logging."""
        self.operations.append({
            "timestamp": datetime.now().isoformat(),
            "operation": operation,
            **details
        })

    def save_log(self) -> None:
        """Save operation log to file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = self.log_dir / f"cleaner_log_{timestamp}.json"

        log_data = {
            "timestamp": datetime.now().isoformat(),
            "target_directory": str(self.root),
            "config": {
                "dry_run": self.config.dry_run,
                "recursive": self.config.recursive
            },
            "statistics": self.stats,
            "operations": self.operations
        }

        with log_file.open("w") as f:
            json.dump(log_data, f, indent=2)

        logger.info(f"Operation log saved to: {log_file}")

    def _get_files(self, directory: str = ".", recursive: bool = None) -> list[Path]:
        """Get list of files based on configuration."""
        target_dir = self.root / directory if directory != "." else self.root

        if recursive is None:
            recursive = self.config.recursive

        if recursive:
            files = list(target_dir.rglob("*"))
        else:
            files = list(target_dir.iterdir())

        return [f for f in files if f.is_file()]

    def _get_folders(self, directory: str = ".", recursive: bool = None) -> list[Path]:
        """Get list of folders based on configuration."""
        target_dir = self.root / directory if directory != "." else self.root

        if recursive is None:
            recursive = self.config.recursive

        if recursive:
            folders = list(target_dir.rglob("*"))
        else:
            folders = list(target_dir.iterdir())

        return [f for f in folders if f.is_dir()]

    def _should_exclude(self, path: Path, exclude_patterns: list[str] = None) -> bool:
        """Check if path should be excluded."""
        if exclude_patterns:
            for pattern in exclude_patterns:
                if pattern in path.name or path.match(pattern):
                    return True
        return False

    def _get_file_hash(self, file_path: Path) -> str:
        """Calculate MD5 hash of a file (chunked for large files)."""
        hasher = hashlib.md5()
        with file_path.open("rb") as f:
            while chunk := f.read(8192):
                hasher.update(chunk)
        return hasher.hexdigest()

    def remove_old_files(
        self,
        days: int = 30,
        extensions: list[str] = None,
        exclude_patterns: list[str] = None,
        directory: str = "."
    ) -> dict[str, int]:
        """Remove files older than specified days."""
        logger.info(f"\n{'='*60}")
        logger.info(f"REMOVE OLD FILES (>{days} days)")
        logger.info(f"{'='*60}")

        cutoff = datetime.now() - timedelta(days=days)
        files = self._get_files(directory)

        if extensions:
            files = [f for f in files if f.suffix.lower() in extensions]

        to_delete = []
        for file_path in files:
            if self._should_exclude(file_path, exclude_patterns):
                continue

            mtime = datetime.fromtimestamp(file_path.stat().st_mtime)
            if mtime < cutoff:
                age_days = (datetime.now() - mtime).days
                size_mb = file_path.stat().st_size / (1024 * 1024)
                to_delete.append(file_path)
                logger.info(f"  {file_path.name} ({age_days} days old, {size_mb:.2f} MB)")

        logger.info(f"\nFound {len(to_delete)} files to delete")

        if not self.config.confirm_required:
            return self._delete_files(to_delete)

        if confirm_action("Proceed with deletion?", default=False):
            return self._delete_files(to_delete)

        logger.info("Operation cancelled.")
        return self.stats

    def delete_empty_folders(
        self,
        exclude_patterns: list[str] = None,
        directory: str = ".",
        recursive: bool = None
    ) -> dict[str, int]:
        """Delete empty folders."""
        logger.info(f"\n{'='*60}")
        logger.info("DELETE EMPTY FOLDERS")
        logger.info(f"{'='*60}")

        folders = self._get_folders(directory, recursive)
        preserved = PRESERVED_FOLDERS + (exclude_patterns or [])

        to_delete = []
        for folder_path in folders:
            if self._should_exclude(folder_path, preserved):
                continue

            try:
                contents = list(folder_path.iterdir())
                if not contents:
                    to_delete.append(folder_path)
                    logger.info(f"  {folder_path.relative_to(self.root)}/")
            except PermissionError:
                logger.debug(f"Cannot access: {folder_path}")

        logger.info(f"\nFound {len(to_delete)} empty folders to delete")

        if not self.config.confirm_required:
            return self._delete_folders(to_delete)

        if confirm_action("Proceed with deletion?", default=False):
            return self._delete_folders(to_delete)

        logger.info("Operation cancelled.")
        return self.stats

    def clean_temporary_files(
        self,
        patterns: list[str] = None,
        exclude_patterns: list[str] = None,
        directory: str = ".",
        recursive: bool = None
    ) -> dict[str, int]:
        """Clean temporary and cache files."""
        logger.info(f"\n{'='*60}")
        logger.info("CLEAN TEMPORARY FILES")
        logger.info(f"{'='*60}")

        patterns = patterns or TEMPORARY_PATTERNS
        files = self._get_files(directory, recursive)

        to_delete = []
        for file_path in files:
            if self._should_exclude(file_path, exclude_patterns):
                continue

            for pattern in patterns:
                if pattern in file_path.name or file_path.match(pattern):
                    size_mb = file_path.stat().st_size / (1024 * 1024)
                    to_delete.append(file_path)
                    logger.info(f"  {file_path.name} ({size_mb:.2f} MB)")
                    break

        logger.info(f"\nFound {len(to_delete)} temporary files to delete")

        if not self.config.confirm_required:
            return self._delete_files(to_delete)

        if confirm_action("Proceed with deletion?", default=False):
            return self._delete_files(to_delete)

        logger.info("Operation cancelled.")
        return self.stats

    def identify_large_files(
        self,
        size_mb: int = 10,
        directory: str = ".",
        recursive: bool = None,
        delete: bool = False
    ) -> dict[str, int]:
        """Identify and optionally delete large files."""
        logger.info(f"\n{'='*60}")
        logger.info(f"LARGE FILES DETECTION (> {size_mb} MB)")
        logger.info(f"{'='*60}")

        files = self._get_files(directory, recursive)
        size_bytes = size_mb * 1024 * 1024

        to_delete = []
        for file_path in files:
            file_size = file_path.stat().st_size
            if file_size > size_bytes:
                file_size_mb = file_size / (1024 * 1024)
                logger.info(f"  {file_path.name} ({file_size_mb:.2f} MB)")
                if delete:
                    to_delete.append(file_path)

        if delete:
            logger.info(f"\nFound {len(to_delete)} large files to delete")

            if not self.config.confirm_required:
                return self._delete_files(to_delete)

            if confirm_action("Proceed with deletion?", default=False):
                return self._delete_files(to_delete)

            logger.info("Operation cancelled.")
        else:
            logger.info(f"\nFound {len(files) if not size_mb else sum(1 for f in files if f.stat().st_size > size_bytes)} large files")

        return self.stats

    def clean_log_files(
        self,
        days: int = 30,
        directory: str = ".",
        recursive: bool = None
    ) -> dict[str, int]:
        """Clean old log files."""
        logger.info(f"\n{'='*60}")
        logger.info(f"CLEAN LOG FILES (>{days} days old)")
        logger.info(f"{'='*60}")

        files = self._get_files(directory, recursive)
        log_patterns = [".log", ".txt", ".out", ".err"]

        cutoff = datetime.now() - timedelta(days=days)

        to_delete = []
        for file_path in files:
            if file_path.suffix.lower() not in log_patterns:
                continue

            mtime = datetime.fromtimestamp(file_path.stat().st_mtime)
            if mtime < cutoff:
                age_days = (datetime.now() - mtime).days
                size_mb = file_path.stat().st_size / (1024 * 1024)
                to_delete.append(file_path)
                logger.info(f"  {file_path.name} ({age_days} days old, {size_mb:.2f} MB)")

        logger.info(f"\nFound {len(to_delete)} old log files to delete")

        if not self.config.confirm_required:
            return self._delete_files(to_delete)

        if confirm_action("Proceed with deletion?", default=False):
            return self._delete_files(to_delete)

        logger.info("Operation cancelled.")
        return self.stats

    def clean_download_folder(
        self,
        directory: str = ".",
        patterns: list[str] = None
    ) -> dict[str, int]:
        """Clean partial and corrupted download files."""
        logger.info(f"\n{'='*60}")
        logger.info("CLEAN DOWNLOAD FOLDER")
        logger.info(f"{'='*60}")

        patterns = patterns or DOWNLOAD_PATTERNS
        files = self._get_files(directory)

        to_delete = []
        for file_path in files:
            for pattern in patterns:
                if pattern in file_path.name or file_path.suffix.lower() == pattern.replace("*", ""):
                    size_mb = file_path.stat().st_size / (1024 * 1024)
                    to_delete.append(file_path)
                    logger.info(f"  {file_path.name} ({size_mb:.2f} MB)")
                    break

        logger.info(f"\nFound {len(to_delete)} incomplete downloads to delete")

        if not self.config.confirm_required:
            return self._delete_files(to_delete)

        if confirm_action("Proceed with deletion?", default=False):
            return self._delete_files(to_delete)

        logger.info("Operation cancelled.")
        return self.stats

    def clean_thumbnails(
        self,
        patterns: list[str] = None,
        exclude_patterns: list[str] = None,
        directory: str = ".",
        recursive: bool = None
    ) -> dict[str, int]:
        """Clean thumbnail and cache files."""
        logger.info(f"\n{'='*60}")
        logger.info("CLEAN THUMBNAILS & CACHE")
        logger.info(f"{'='*60}")

        patterns = patterns or THUMBNAIL_PATTERNS
        files = self._get_files(directory, recursive)

        to_delete = []
        for file_path in files:
            if self._should_exclude(file_path, exclude_patterns):
                continue

            for pattern in patterns:
                if pattern in file_path.name or file_path.name == pattern:
                    size_mb = file_path.stat().st_size / (1024 * 1024)
                    to_delete.append(file_path)
                    logger.info(f"  {file_path.name} ({size_mb:.2f} MB)")
                    break

        logger.info(f"\nFound {len(to_delete)} thumbnail files to delete")

        if not self.config.confirm_required:
            return self._delete_files(to_delete)

        if confirm_action("Proceed with deletion?", default=False):
            return self._delete_files(to_delete)

        logger.info("Operation cancelled.")
        return self.stats

    def find_duplicates_recursive(
        self,
        directory: str = ".",
        recursive: bool = True,
        keep_newest: bool = True,
        min_file_size_bytes: int = 1
    ) -> dict[str, int]:
        """Find and optionally remove duplicate files recursively."""
        logger.info(f"\n{'='*60}")
        logger.info("FIND DUPLICATES (RECURSIVE)")
        logger.info(f"{'='*60}")

        target_dir = self.root / directory if directory != "." else self.root
        hashes: dict[str, list[Path]] = {}

        for item in target_dir.rglob("*"):
            if not item.is_file():
                continue

            if item.stat().st_size < min_file_size_bytes:
                logger.debug(f"Skipping small file: {item.name}")
                continue

            try:
                file_hash = self._get_file_hash(item)
                hashes.setdefault(file_hash, []).append(item)
            except Exception as e:
                logger.warning(f"Could not hash {item.name}: {e}")

        duplicates = {h: paths for h, paths in hashes.items() if len(paths) > 1}

        duplicate_count = sum(len(paths) - 1 for paths in duplicates.values())
        logger.info(f"\nFound {len(duplicates)} duplicate groups ({duplicate_count} duplicate files)")

        for file_hash, paths in list(duplicates.items())[:5]:
            logger.info(f"  Group: {[p.name for p in paths]}")

        if len(duplicates) > 5:
            logger.info(f"  ... and {len(duplicates) - 5} more groups")

        to_delete = []
        for file_hash, paths in duplicates.items():
            if len(paths) <= 1:
                continue

            if keep_newest:
                sorted_files = sorted(paths, key=lambda p: p.stat().st_mtime, reverse=True)
                to_keep = sorted_files[0]
                to_delete.extend(sorted_files[1:])
            else:
                sorted_files = sorted(paths, key=lambda p: p.stat().st_mtime)
                to_keep = sorted_files[0]
                to_delete.extend(sorted_files[1:])

        logger.info(f"\nWill delete {len(to_delete)} duplicate files (keeping newest)")

        if not self.config.confirm_required:
            return self._delete_files(to_delete)

        if confirm_action("Proceed with deletion?", default=False):
            return self._delete_files(to_delete)

        logger.info("Operation cancelled.")
        return self.stats

    def _delete_files(self, files: list[Path]) -> dict[str, int]:
        """Delete a list of files."""
        for file_path in files:
            try:
                size_mb = file_path.stat().st_size / (1024 * 1024)

                if self.config.dry_run:
                    logger.info(f"[DRY RUN] Would delete: {file_path.name}")
                    self.stats["files_deleted"] += 1
                    self.stats["space_freed_mb"] += size_mb
                else:
                    file_path.unlink()
                    logger.info(f"Deleted: {file_path.name}")
                    self.stats["files_deleted"] += 1
                    self.stats["space_freed_mb"] += size_mb

                    self._log_operation("delete_file", {
                        "file": str(file_path),
                        "size_mb": size_mb
                    })

            except Exception as e:
                logger.error(f"Failed to delete {file_path.name}: {e}")
                self.stats["errors"] += 1

        return self.stats

    def _delete_folders(self, folders: list[Path]) -> dict[str, int]:
        """Delete a list of folders."""
        for folder_path in folders:
            try:
                if self.config.dry_run:
                    logger.info(f"[DRY RUN] Would delete folder: {folder_path.name}")
                    self.stats["folders_deleted"] += 1
                else:
                    shutil.rmtree(folder_path)
                    logger.info(f"Deleted folder: {folder_path.name}")
                    self.stats["folders_deleted"] += 1

                    self._log_operation("delete_folder", {
                        "folder": str(folder_path)
                    })

            except Exception as e:
                logger.error(f"Failed to delete {folder_path.name}: {e}")
                self.stats["errors"] += 1

        return self.stats

    def get_summary(self) -> str:
        """Generate formatted summary report."""
        mode = "DRY RUN" if self.config.dry_run else "LIVE"

        return f"""
{'='*60}
           CLEANER SUMMARY ({mode})
{'='*60}

Target Directory: {self.root}
Operations Performed:
  ├─ Files Deleted: {self.stats['files_deleted']}
  ├─ Folders Deleted: {self.stats['folders_deleted']}
  ├─ Space Freed: {self.stats['space_freed_mb']:.2f} MB
  └─ Errors: {self.stats['errors']}

{'='*60}
"""

    def load_workflow(self, workflow_path: Path) -> WorkflowConfig:
        """Load and validate workflow configuration."""
        if not workflow_path.exists():
            raise FileNotFoundError(f"Workflow file not found: {workflow_path}")

        with workflow_path.open("r") as f:
            data = json.load(f)

        operations = [OperationConfig(**op) for op in data.get("operations", [])]

        return WorkflowConfig(
            description=data.get("description", ""),
            dry_run=data.get("dry_run", self.config.dry_run),
            recursive=data.get("recursive", self.config.recursive),
            operations=operations
        )

    def execute_workflow(self, workflow: WorkflowConfig) -> bool:
        """Execute a complete workflow."""
        logger.info(f"\n{'='*60}")
        logger.info(f"WORKFLOW: {workflow.description}")
        logger.info(f"{'='*60}")
        logger.info(f"Operations: {len(workflow.operations)}")
        logger.info(f"Dry Run: {'YES' if workflow.dry_run else 'NO'}")
        logger.info(f"Recursive: {'YES' if workflow.recursive else 'NO'}")

        original_dry_run = self.config.dry_run
        original_recursive = self.config.recursive

        self.config.dry_run = workflow.dry_run
        self.config.recursive = workflow.recursive

        for i, op in enumerate(workflow.operations, 1):
            logger.info(f"\n[{i}/{len(workflow.operations)}] {op.operation_type.upper()}")

            try:
                if op.operation_type == "remove_old_files":
                    self.remove_old_files(
                        days=op.days or 30,
                        extensions=op.extensions,
                        exclude_patterns=op.patterns,
                        directory=op.directory
                    )
                elif op.operation_type == "delete_empty_folders":
                    self.delete_empty_folders(
                        exclude_patterns=op.patterns,
                        directory=op.directory,
                        recursive=op.recursive
                    )
                elif op.operation_type == "clean_temporary_files":
                    self.clean_temporary_files(
                        patterns=op.patterns,
                        exclude_patterns=op.extensions,
                        directory=op.directory,
                        recursive=op.recursive
                    )
                elif op.operation_type == "identify_large_files":
                    self.identify_large_files(
                        size_mb=op.size_mb or 10,
                        directory=op.directory,
                        recursive=op.recursive,
                        delete=True
                    )
                elif op.operation_type == "clean_log_files":
                    self.clean_log_files(
                        days=op.days or 30,
                        directory=op.directory,
                        recursive=op.recursive
                    )
                elif op.operation_type == "clean_download_folder":
                    self.clean_download_folder(
                        directory=op.directory,
                        patterns=op.patterns
                    )
                elif op.operation_type == "clean_thumbnails":
                    self.clean_thumbnails(
                        patterns=op.patterns,
                        exclude_patterns=op.extensions,
                        directory=op.directory,
                        recursive=op.recursive
                    )
                elif op.operation_type == "find_duplicates_recursive":
                    self.find_duplicates_recursive(
                        directory=op.directory,
                        recursive=op.recursive if op.recursive is not None else True,
                        keep_newest=True
                    )
                else:
                    logger.warning(f"Unknown operation: {op.operation_type}")

            except Exception as e:
                logger.error(f"Operation failed: {e}")
                self.stats["errors"] += 1

        self.config.dry_run = original_dry_run
        self.config.recursive = original_recursive

        logger.info("\n" + self.get_summary())
        self.save_log()

        return self.stats["errors"] == 0


# ==================== Interactive Menu ====================

def confirm_action(message: str, default: bool = False) -> bool:
    """Prompt user for yes/no confirmation."""
    prompt = f"{message} (y/N): " if not default else f"{message} (Y/n): "
    response = input(prompt).strip().lower()

    if not response:
        return default

    return response in ("y", "yes")


def display_menu(target_dir: Path) -> int:
    """Display interactive menu and return user choice."""
    print(f"\n{'='*60}")
    print(f"              FILE CLEANER - MENU")
    print(f"{'='*60}")
    print(f"Target: {target_dir}\n")

    print("Operations:")
    print("  1. Remove old files (by date)")
    print("  2. Delete empty folders")
    print("  3. Clean temporary files")
    print("  4. Identify large files")
    print("  5. Clean log files")
    print("  6. Clean download folder")
    print("  7. Clean thumbnail caches")
    print("  8. Find duplicates (recursive)")
    print("  9. Load workflow.json")
    print("  0. Exit")

    choice = input("\nSelect operation [1-9, 0]: ").strip()
    try:
        return int(choice)
    except ValueError:
        return -1


def run_interactive(cleaner: FileCleaner):
    """Run interactive menu loop."""
    while True:
        choice = display_menu(cleaner.root)

        if choice == 0:
            print("\nExiting...")
            break

        elif choice == 1:
            days = input("Files older than [days, default=30]: ").strip()
            days = int(days) if days else 30
            ext_input = input("Extension filter (comma-separated, or 'all'): ").strip()
            extensions = [e.strip() for e in ext_input.split(",")] if ext_input and ext_input != "all" else []

            recursive = confirm_action("Recursive scan?", default=False)
            cleaner.config.recursive = recursive
            cleaner.remove_old_files(days=days, extensions=extensions)

        elif choice == 2:
            recursive = confirm_action("Recursive scan?", default=False)
            cleaner.config.recursive = recursive
            cleaner.delete_empty_folders()

        elif choice == 3:
            recursive = confirm_action("Recursive scan?", default=False)
            cleaner.config.recursive = recursive
            cleaner.clean_temporary_files()

        elif choice == 4:
            size_mb = input("Large file threshold [MB, default=10]: ").strip()
            size_mb = int(size_mb) if size_mb else 10
            recursive = confirm_action("Recursive scan?", default=False)
            cleaner.config.recursive = recursive

            delete_large = confirm_action("Delete large files? (default: list only)", default=False)
            cleaner.identify_large_files(size_mb=size_mb, delete=delete_large)

        elif choice == 5:
            days = input("Log files older than [days, default=30]: ").strip()
            days = int(days) if days else 30
            recursive = confirm_action("Recursive scan?", default=False)
            cleaner.config.recursive = recursive
            cleaner.clean_log_files(days=days)

        elif choice == 6:
            cleaner.clean_download_folder()

        elif choice == 7:
            recursive = confirm_action("Recursive scan?", default=False)
            cleaner.config.recursive = recursive
            cleaner.clean_thumbnails()

        elif choice == 8:
            recursive = confirm_action("Recursive scan? (default: yes): ", default=True)
            cleaner.config.recursive = recursive
            cleaner.find_duplicates_recursive()

        elif choice == 9:
            workflow_file = input("Workflow file path [default: workflow.json]: ").strip()
            workflow_file = Path(workflow_file) if workflow_file else Path("workflow.json")

            try:
                workflow = cleaner.load_workflow(workflow_file)
                cleaner.execute_workflow(workflow)
            except FileNotFoundError as e:
                logger.error(f"Error: {e}")

        else:
            print("Invalid choice. Please try again.")

        if choice != 0:
            print("\n" + cleaner.get_summary())
            another = confirm_action("Run another operation?")
            if not another:
                print("\nExiting...")
                break


# ==================== CLI Interface ====================

def create_parser() -> argparse.ArgumentParser:
    """Create argument parser for CLI."""
    parser = argparse.ArgumentParser(
        description="Advanced file cleaning tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode (default)
  python file_cleaner.py "C:\\Users\\...\\Downloads"

  # Remove old files
  python file_cleaner.py "C:\\Users\\...\\Downloads" --recursive --days 30

  # Execute workflow
  python file_cleaner.py "C:\\Users\\...\\Downloads" --workflow cleanup.json

  # Clean temporary files
  python file_cleaner.py "C:\\Users\\...\\Downloads" --operation clean_temp --recursive
        """
    )

    parser.add_argument(
        "target_dir",
        type=Path,
        help="Directory to clean"
    )

    parser.add_argument(
        "--workflow", "-w",
        type=Path,
        help="Path to workflow JSON file"
    )

    parser.add_argument(
        "--operation", "-o",
        type=str,
        help="Operation to execute directly (skip menu)"
    )

    parser.add_argument(
        "--dry-run", "-n",
        action="store_true",
        help="Preview changes without modifying files"
    )

    parser.add_argument(
        "--recursive", "-r",
        action="store_true",
        help="Recursive scan of directories"
    )

    parser.add_argument(
        "--force",
        action="store_true",
        help="Skip confirmation prompts (DANGEROUS)"
    )

    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show detailed output"
    )

    return parser


def main():
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    try:
        config = CleanerConfig(
            dry_run=args.dry_run or True,
            recursive=args.recursive,
            confirm_required=not args.force
        )

        cleaner = FileCleaner(target_dir=args.target_dir, config=config)

        if args.workflow:
            workflow = cleaner.load_workflow(args.workflow)
            success = cleaner.execute_workflow(workflow)
            return 0 if success else 1

        elif args.operation:
            logger.info(f"Executing operation: {args.operation}")

            if args.operation == "remove_old_files":
                cleaner.remove_old_files(days=30)
            elif args.operation == "delete_empty_folders":
                cleaner.delete_empty_folders()
            elif args.operation == "clean_temp":
                cleaner.clean_temporary_files()
            elif args.operation == "large_files":
                cleaner.identify_large_files()
            elif args.operation == "clean_logs":
                cleaner.clean_log_files()
            elif args.operation == "clean_downloads":
                cleaner.clean_download_folder()
            elif args.operation == "clean_thumbs":
                cleaner.clean_thumbnails()
            elif args.operation == "find_duplicates":
                cleaner.find_duplicates_recursive()
            else:
                logger.error(f"Unknown operation: {args.operation}")
                return 1

            print("\n" + cleaner.get_summary())
            return 0

        else:
            run_interactive(cleaner)
            return 0

    except FileNotFoundError as e:
        logger.error(f"Error: {e}")
        return 1
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        return 130
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    exit(main())
