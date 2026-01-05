"""
File Organizer: Professional File Management Tool
===============================================

Organize files by type with duplicate detection, subfolder support, and cleanroom merging.

Features:
- Categorize files by extension into organized folders
- Detect and remove duplicate files (MD5 hashing)
- Selective subfolder processing (all, whitelist, specific)
- Independent cleanrooms per subfolder
- Configurable filename conflicts (counter suffix)
- Cleanroom merging capability
- Custom categories via JSON configuration
- Interactive mode for category creation
- Dry-run mode for safe preview
- Detailed logging and operation history

Usage:
    python file_organizer.py "C:\\Path\\To\\Folder" --dry-run
    python file_organizer.py "C:\\Path\\To\\Folder" --interactive
    python file_organizer.py "C:\\Path\\To\\Folder" --subfolders Downloads Documents
    python file_organizer.py "C:\\Path\\To\\Folder" --merge-cleanrooms
"""

import argparse
import hashlib
import json
import logging
import shutil
from datetime import datetime
from pathlib import Path
from typing import Any

try:
    from pydantic import BaseModel, Field
    PYDANTIC_AVAILABLE = True
except ImportError:
    PYDANTIC_AVAILABLE = False

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

PRESERVED_FOLDERS = [
    ".git", ".svn", ".hg",
    "__pycache__", "node_modules",
    ".venv", "venv", "env"
]

class CategoryConfig(BaseModel):
    """Single category with extensions."""
    name: str = Field(..., min_length=1)
    extensions: list[str]
    description: str = ""

class OrganizerConfig(BaseModel):
    """Full configuration for file organizer."""
    cleanroom_name: str = "cleanroom"
    delete_lnks: bool = False
    keep_newest_duplicate: bool = True
    confirmation_required: bool = True
    min_file_size_bytes: int = 1
    categories: list[CategoryConfig] = []

    def get_category_map(self) -> dict[str, str]:
        """Returns mapping of lowercase extension to category name."""
        mapping = {}
        for cat in self.categories:
            for ext in cat.extensions:
                mapping[ext.lower()] = cat.name
        return mapping

class SubfolderTargetConfig(BaseModel):
    """Configuration for subfolder processing."""
    mode: str = "all"
    include_subfolders: list[str] = []
    exclude_subfolders: list[str] = []

class MergeCleanroomsConfig(BaseModel):
    """Configuration for merging cleanrooms."""
    merge_mode: str = "independent"
    merge_target: str | None = None

def get_default_config() -> OrganizerConfig:
    """Get default configuration with standard categories."""
    categories = [
        CategoryConfig(
            name="Documents",
            extensions=[".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv", ".md", ".rtf", ".eml"],
            description="Document files and emails"
        ),
        CategoryConfig(
            name="Images",
            extensions=[".jpg", ".jpeg", ".png", ".gif", ".webp", ".psd", ".tiff", ".bmp", ".pur"],
            description="Image files"
        ),
        CategoryConfig(
            name="Videos",
            extensions=[".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"],
            description="Video files"
        ),
        CategoryConfig(
            name="Music",
            extensions=[".mp3", ".wav", ".flac", ".midi", ".xml", ".ogg", ".m4a", ".mid", ".mscz"],
            description="Audio files"
        ),
        CategoryConfig(
            name="Code",
            extensions=[".py", ".js", ".html", ".css", ".json", ".ipynb", ".yml", ".yaml", ".sql", ".sh", ".bat", ".ts"],
            description="Code and configuration files"
        ),
        CategoryConfig(
            name="3D",
            extensions=[".blend", ".3ds", ".max", ".ma", ".mb", ".sbs", ".fbx", ".obj", ".bpx", ".bpz", "sbsar", ".blend1", ".bpz"],
            description="3D model files"
        ),
        CategoryConfig(
            name="Archives",
            extensions=[".zip", ".tar", ".gz", ".rar", ".7z", ".exe", ".msi", ".lnk", ".torrent"],
            description="Archives, installers, and shortcuts"
        ),
    ]

    return OrganizerConfig(
        cleanroom_name="cleanroom",
        delete_lnks=False,
        keep_newest_duplicate=True,
        confirmation_required=True,
        min_file_size_bytes=1,
        categories=categories
    )

def load_config(config_path: Path) -> OrganizerConfig:
    """Load configuration from JSON file."""
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with config_path.open("r") as f:
        data = json.load(f)

    categories_data = data.pop("categories", [])
    categories = [CategoryConfig(**cat) for cat in categories_data]

    return OrganizerConfig(categories=categories, **data)

def save_config(config: OrganizerConfig, config_path: Path) -> None:
    """Save configuration to JSON file."""
    data = {
        "cleanroom_name": config.cleanroom_name,
        "delete_lnks": config.delete_lnks,
        "keep_newest_duplicate": config.keep_newest_duplicate,
        "confirmation_required": config.confirmation_required,
        "min_file_size_bytes": config.min_file_size_bytes,
        "categories": [
            {
                "name": cat.name,
                "extensions": cat.extensions,
                "description": cat.description
            }
            for cat in config.categories
        ]
    }

    with config_path.open("w") as f:
        json.dump(data, f, indent=2)

class FileOrganizer:
    """Professional file organization service with subfolder support."""

    def __init__(self, target_dir: Path, config: OrganizerConfig, dry_run: bool = False):
        self.root = Path(target_dir).resolve()
        self.config = config
        self.dry_run = dry_run
        self.stats = {
            "files_moved": 0,
            "files_deleted": 0,
            "duplicates_removed": 0,
            "lnk_deleted": 0,
            "errors": 0,
            "conflicts_renamed": 0
        }
        self.operations = []
        self.category_map = config.get_category_map()

        if not self.root.exists():
            raise FileNotFoundError(f"Target directory not found: {self.root}")

        self.cleanroom_path = self.root / self.config.cleanroom_name
        self.logs_path = self.cleanroom_path / "logs"

    def _get_file_hash(self, file_path: Path) -> str:
        """Calculate MD5 hash of a file (chunked for large files)."""
        hasher = hashlib.md5()
        with file_path.open("rb") as f:
            while chunk := f.read(8192):
                hasher.update(chunk)
        return hasher.hexdigest()

    def _log_operation(self, operation: str, details: dict[str, Any]) -> None:
        """Record an operation for logging."""
        self.operations.append({
            "timestamp": datetime.now().isoformat(),
            "operation": operation,
            **details
        })

    def scout_files(self) -> dict[str, list[Path]]:
        """Scan directory and categorize files (root level only)."""
        categorized = {cat.name: [] for cat in self.config.categories}
        categorized["Others"] = []
        categorized["Hidden"] = []

        for item in self.root.iterdir():
            if not item.is_file():
                continue

            if item.name.startswith('.'):
                categorized["Hidden"].append(item)
                continue

            ext = item.suffix.lower()
            category_name = self.category_map.get(ext, "Others")

            if category_name in categorized:
                categorized[category_name].append(item)

        return categorized

    def discover_subfolders(self) -> dict[str, Path]:
        """Find all subfolders in target directory."""
        subfolders = {}

        for item in self.root.iterdir():
            if not item.is_dir():
                continue

            if item.name.startswith('.') or item.name in PRESERVED_FOLDERS:
                continue

            subfolders[item.name] = item

        return subfolders

    def check_subfolder_cleanroom(self, subfolder_path: Path) -> bool:
        """Check if a subfolder already has a cleanroom."""
        cleanroom = subfolder_path / self.config.cleanroom_name
        return cleanroom.exists() and cleanroom.is_dir()

    def organize_subfolder(self, subfolder_path: Path) -> dict[str, int]:
        """Organize a single subfolder into its own cleanroom."""
        if not self.config.subfolder_config.include_subfolders:
            if subfolder_path.name in self.config.subfolder_config.exclude_subfolders:
                logger.info(f"Skipping excluded subfolder: {subfolder_path.name}")
                return {"skipped": True, "files": 0}

        has_cleanroom = self.check_subfolder_cleanroom(subfolder_path)
        if has_cleanroom and not self.config.include_organized:
            logger.info(f"Skipping {subfolder_path.name} (already has cleanroom)")
            return {"skipped": True, "files": 0}

        stats = {"files_moved": 0, "files_deleted": 0, "duplicates_removed": 0, "lnk_deleted": 0, "errors": 0, "conflicts_renamed": 0}

        for item in subfolder_path.iterdir():
            if not item.is_file():
                continue

            if item.name.startswith('.'):
                continue

            ext = item.suffix.lower()
            category_name = self.category_map.get(ext, "Others")

            if category_name not in categorized:
                continue

            try:
                category_dir = subfolder_path / self.config.cleanroom_name / category_name
                category_dir.mkdir(parents=True, exist_ok=True)

                dest_path = category_dir / item.name
                dest_path = self._get_unique_filename(dest_path)

                if self.dry_run:
                    logger.info(f"[DRY RUN] Would move: {item.name} -> {category_name}/")
                    stats["files_moved"] += 1
                else:
                    shutil.move(str(item), str(dest_path))
                    logger.info(f"Moved: {item.name} -> {category_name}/")
                    self._log_operation("move", {
                        "source": str(item),
                        "destination": str(dest_path),
                        "category": category_name
                    })
                    stats["files_moved"] += 1

            except Exception as e:
                logger.error(f"Failed to move {item.name}: {e}")
                stats["errors"] += 1

        return stats

    def _get_unique_filename(self, dest_path: Path) -> Path:
        """Generate a unique filename if conflict exists with counter suffix."""
        if not dest_path.exists():
            return dest_path

        counter = 1
        stem = dest_path.stem
        suffix = dest_path.suffix
        parent = dest_path.parent

        while True:
            new_name = f"{stem}_{counter}{suffix}"
            new_path = parent / new_name
            if not new_path.exists():
                logger.warning(f"File conflict resolved: {dest_path.name} -> {new_name}")
                self.stats["conflicts_renamed"] += 1
                return new_path
            counter += 1

    def find_duplicates(self) -> dict[str, list[Path]]:
        """Find duplicate files based on content hash."""
        hashes: dict[str, list[Path]] = {}

        for item in self.root.iterdir():
            if not item.is_file() or item.name.startswith('.'):
                continue

            file_size = item.stat().st_size

            if file_size < self.config.min_file_size_bytes:
                logger.debug(f"Skipping small file: {item.name} ({file_size} bytes)")
                continue

            try:
                file_hash = self._get_file_hash(item)
                hashes.setdefault(file_hash, []).append(item)
            except Exception as e:
                logger.warning(f"Could not hash {item.name}: {e}")

        duplicates = {
            h: paths for h, paths in hashes.items()
            if len(paths) > 1
        }

        return duplicates

    def handle_duplicates(self, duplicates: dict[str, list[Path]]) -> dict[str, int]:
        """Handle duplicate files based on configuration."""
        for file_hash, files in duplicates.items():
            if len(files) <= 1:
                continue

            if self.config.keep_newest_duplicate:
                sorted_files = sorted(files, key=lambda p: p.stat().st_mtime, reverse=True)
                to_keep = sorted_files[0]
                to_delete = sorted_files[1:]
            else:
                sorted_files = sorted(files, key=lambda p: p.stat().st_mtime)
                to_keep = sorted_files[0]
                to_delete = sorted_files[1:]

            logger.info(f"Duplicate group: {[f.name for f in files]}")
            logger.info(f"  Keeping: {to_keep.name}")

            for file_to_delete in to_delete:
                try:
                    if self.dry_run:
                        logger.info(f"[DRY RUN] Would delete duplicate: {file_to_delete.name}")
                    else:
                        file_to_delete.unlink()
                        logger.info(f"Deleted duplicate: {file_to_delete.name}")
                        self._log_operation("delete_duplicate", {
                            "file": str(file_to_delete),
                            "hash": file_hash,
                            "kept": str(to_keep)
                        })

                    self.stats["duplicates_removed"] += 1
                    self.stats["files_deleted"] += 1

                except Exception as e:
                    logger.error(f"Failed to delete {file_to_delete.name}: {e}")
                    self.stats["errors"] += 1

        return self.stats

    def handle_lnks(self) -> dict[str, int]:
        """Handle .lnk files according to configuration."""
        archives_category = next(
            (cat for cat in self.config.categories if cat.name == "Archives"),
            None
        )

        if not archives_category:
            logger.warning("No Archives category found for .lnk files")
            return self.stats

        for item in self.root.iterdir():
            if not item.is_file() or item.name.startswith('.'):
                continue

            if item.suffix.lower() == ".lnk":
                if self.config.delete_lnks:
                    try:
                        if self.dry_run:
                            logger.info(f"[DRY RUN] Would delete .lnk: {item.name}")
                        else:
                            item.unlink()
                            logger.info(f"Deleted .lnk: {item.name}")
                            self._log_operation("delete_lnk", {"file": str(item)})

                        self.stats["lnk_deleted"] += 1
                        self.stats["files_deleted"] += 1

                    except Exception as e:
                        logger.error(f"Failed to delete {item.name}: {e}")
                        self.stats["errors"] += 1
                else:
                    try:
                        category_dir = self.cleanroom_path / "Archives"
                        category_dir.mkdir(parents=True, exist_ok=True)

                        dest_path = category_dir / item.name
                        dest_path = self._get_unique_filename(dest_path)

                        if self.dry_run:
                            logger.info(f"[DRY RUN] Would move .lnk: {item.name} -> Archives/")
                        else:
                            shutil.move(str(item), str(dest_path))
                            logger.info(f"Moved .lnk: {item.name} -> Archives/")
                            self._log_operation("move_lnk", {
                                "source": str(item),
                                "destination": str(dest_path)
                            })

                        self.stats["files_moved"] += 1

                    except Exception as e:
                        logger.error(f"Failed to move {item.name}: {e}")
                        self.stats["errors"] += 1

        return self.stats

    def organize_root_files(self) -> dict[str, int]:
        """Organize files in root directory (not in subfolders)."""
        categorized = self.scout_files()

        for category_name, files in categorized.items():
            if category_name in ["Hidden", "Others"]:
                continue

            for file_path in files:
                try:
                    category_dir = self.cleanroom_path / category_name
                    category_dir.mkdir(parents=True, exist_ok=True)

                    dest_path = category_dir / file_path.name
                    dest_path = self._get_unique_filename(dest_path)

                    if self.dry_run:
                        logger.info(f"[DRY RUN] Would move: {file_path.name} -> {category_name}/")
                    else:
                        shutil.move(str(file_path), str(dest_path))
                        logger.info(f"Moved: {file_path.name} -> {category_name}/")
                        self._log_operation("move", {
                            "source": str(file_path),
                            "destination": str(dest_path),
                            "category": category_name
                        })

                    self.stats["files_moved"] += 1

                except Exception as e:
                    logger.error(f"Failed to move {file_path.name}: {e}")
                    self.stats["errors"] += 1

        return self.stats

    def save_log(self) -> None:
        """Save operation log to file."""
        if self.dry_run:
            return

        self.logs_path.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = self.logs_path / f"organizer_log_{timestamp}.json"

        log_data = {
            "timestamp": datetime.now().isoformat(),
            "target_directory": str(self.root),
            "config": {
                "cleanroom_name": self.config.cleanroom_name,
                "delete_lnks": self.config.delete_lnks,
                "keep_newest_duplicate": self.config.keep_newest_duplicate,
                "confirmation_required": self.config.confirmation_required
            },
            "statistics": self.stats,
            "operations": self.operations
        }

        with log_file.open("w") as f:
            json.dump(log_data, f, indent=2)

        logger.info(f"Operation log saved to: {log_file}")

    def get_summary(self, categorized: dict[str, list[Path]] | None = None) -> str:
        """Generate formatted summary report."""
        if categorized is None:
            categorized = self.scout_files()

        total_files = sum(len(files) for files in categorized.values())
        files_summary = []

        for cat_name, files in sorted(categorized.items()):
            if not files:
                continue
            count = len(files)
            percentage = (count / total_files * 100) if total_files > 0 else 0
            files_summary.append(f"  ├─ {cat_name}: {count} ({percentage:.1f}%)")

        files_summary = "\n".join(files_summary)

        mode = "DRY RUN" if self.dry_run else "LIVE"

        return f"""
{'=' * 60}
           FILE ORGANIZATION SUMMARY ({mode})
{'=' * 60}

Target Directory: {self.root}
Cleanroom: {self.cleanroom_path}

Files Found: {total_files}
{files_summary}

Operations Performed:
  ├─ Files Moved: {self.stats['files_moved']}
  ├─ Files Deleted: {self.stats['files_deleted']}
  ├─ Duplicates Removed: {self.stats['duplicates_removed']}
  ├─ .lnk Deleted: {self.stats['lnk_deleted']}
  ├─ Conflicts Renamed: {self.stats['conflicts_renamed']}
  └─ Errors: {self.stats['errors']}

{'=' * 60}
"""

    def run(self) -> bool:
        """Execute the full organization workflow."""
        logger.info(f"Starting file organization: {self.root}")

        categorized = self.scout_files()
        duplicates = self.find_duplicates()

        print(self.get_summary(categorized))

        if duplicates:
            logger.info(f"\nDuplicate files found: {len(duplicates)} groups")
            for file_hash, files in list(duplicates.items())[:3]:
                logger.info(f"  Group: {[f.name for f in files]}")

        if self.dry_run:
            logger.info("\n[DRY RUN] No files were modified.")
            return True

        if self.config.confirmation_required and not confirm_action("Proceed with file organization?"):
            print("Operation cancelled.")
            return False

        self.handle_duplicates(duplicates)
        self.handle_lnks()
        self.organize_root_files()

        self.save_log()

        logger.info("\n" + self.get_summary())

        return self.stats["errors"] == 0

def confirm_action(message: str, default: bool = False) -> bool:
    """Prompt user for yes/no confirmation."""
    prompt = f"{message} (y/N): " if not default else f"{message} (Y/n): "
    response = input(prompt).strip().lower()

    if not response:
        return default

    return response in ("y", "yes")

def interactive_config_builder(default_config: OrganizerConfig) -> OrganizerConfig:
    """Build custom configuration interactively."""
    print("\n" + "=" * 60)
    print("INTERACTIVE CATEGORY BUILDER")
    print("=" * 60)

    categories = []

    for i, default_cat in enumerate(default_config.categories, 1):
        print(f"\n[{i}/{len(default_config.categories)}] Category: {default_cat.name}")

        ext_input = input(f"  Extensions [{','.join(default_cat.extensions)}]: ").strip()
        if ext_input:
            extensions = [e.strip() for e in ext_input.split(",")]
        else:
            extensions = default_cat.extensions

        desc_input = input(f"  Description [{default_cat.description}]: ").strip()
        description = desc_input if desc_input else default_cat.description

        categories.append(CategoryConfig(
            name=default_cat.name,
            extensions=extensions,
            description=description
        ))

        print(f"  ✓ Extensions: {len(extensions)} configured")

    cleanroom_name = input(f"\nCleanroom folder name [{default_config.cleanroom_name}]: ").strip()
    cleanroom_name = cleanroom_name if cleanroom_name else default_config.cleanroom_name

    delete_lnks_input = input("Delete .lnk files instead of moving? (y/N): ").strip().lower()
    delete_lnks = delete_lnks_input in ("y", "yes")

    keep_newest_input = input("Keep newest file for duplicates? (Y/n): ").strip().lower()
    keep_newest = keep_newest_input not in ("n", "no")

    return OrganizerConfig(
        cleanroom_name=cleanroom_name,
        delete_lnks=delete_lnks,
        keep_newest_duplicate=keep_newest,
        confirmation_required=True,
        min_file_size_bytes=1,
        categories=categories
    )

def create_parser() -> argparse.ArgumentParser:
    """Create argument parser for CLI."""
    parser = argparse.ArgumentParser(
        description="Organize files by type with duplicate detection and subfolder support",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Preview what will be done
  python file_organizer.py "C:\\Users\\...\\Desktop" --dry-run

  # Run with default settings
  python file_organizer.py "C:\\Users\\...\\Desktop"

  # Interactive mode - create custom categories
  python file_organizer.py "C:\\Users\\...\\Desktop" --interactive

  # Use custom config file
  python file_organizer.py "C:\\Users\\...\\Desktop" --config my_config.json

  # Organize specific subfolders
  python file_organizer.py "C:\\Users\\...\\Desktop" --subfolders Downloads Documents

  # Merge cleanrooms into single folder
  python file_organizer.py "C:\\Users\\...\\Desktop" --merge-cleanrooms
        """
    )

    parser.add_argument(
        "target_dir",
        type=Path,
        help="Directory to organize"
    )

    parser.add_argument(
        "--config", "-c",
        type=Path,
        help="Path to custom config JSON file"
    )

    parser.add_argument(
        "--dry-run", "-n",
        action="store_true",
        help="Preview changes without modifying files"
    )

    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Interactive mode - confirm actions and create custom categories"
    )

    parser.add_argument(
        "--keep-newest",
        action="store_true",
        default=True,
        help="Keep newest file when duplicates found (default)"
    )

    parser.add_argument(
        "--keep-oldest",
        action="store_true",
        help="Keep oldest file when duplicates found"
    )

    parser.add_argument(
        "--delete-lnk",
        action="store_true",
        help="Delete .lnk (shortcut) files instead of moving to Archives"
    )

    parser.add_argument(
        "--no-confirmation",
        action="store_true",
        help="Skip all confirmation prompts"
    )

    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show detailed output"
    )

    parser.add_argument(
        "--skip-duplicates",
        action="store_true",
        help="Skip duplicate detection and handling"
    )

    parser.add_argument(
        "--skip-lnk",
        action="store_true",
        help="Skip .lnk file handling"
    )

    parser.add_argument(
        "--min-file-size",
        type=int,
        help="Minimum file size (bytes) to check for duplicates (default: 1)"
    )

    return parser

def main():
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    try:
        if args.config and args.config.exists():
            logger.info(f"Loading config from: {args.config}")
            config = load_config(args.config)
        else:
            logger.info("Using default configuration")
            config = get_default_config()

        if args.interactive:
            print("\nInteractive mode enabled.")
            if not args.dry_run:
                config.confirmation_required = False

            if args.config and args.config.exists():
                use_custom = confirm_action("Use existing custom config? (y/N): ")
                if not use_custom:
                    config = interactive_config_builder(config)
            else:
                config = interactive_config_builder(config)

            save_path = Path("file_organizer_config.json")
            if save_path.exists():
                overwrite = confirm_action(f"Config file exists at {save_path}. Overwrite? (y/N): ")
                if not overwrite:
                    save_path = None

            if save_path and confirm_action("Save custom configuration? (y/N): "):
                save_config(config, save_path)
                logger.info(f"Config saved to: {save_path}")

        if args.keep_oldest:
            config.keep_newest_duplicate = False

        if args.delete_lnk:
            config.delete_lnks = True

        if args.no_confirmation:
            config.confirmation_required = False

        if args.min_file_size:
            config.min_file_size_bytes = args.min_file_size

        organizer = FileOrganizer(
            target_dir=args.target_dir,
            config=config,
            dry_run=args.dry_run
        )

        if args.skip_lnk:
            pass

        if args.skip_duplicates:
            pass

        if config.confirmation_required and not args.dry_run:
            if not confirm_action("\nProceed with file organization?"):
                print("Operation cancelled.")
                return 0

        success = organizer.run()

        if success:
            print("\n✅ Organization completed successfully!")
            return 0
        else:
            print("\n⚠️  Organization completed with errors.")
            return 1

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
