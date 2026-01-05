"""
File Management Tools
====================

Professional-grade tools for organizing and managing files locally.

## Tools

- `file_organizer.py`: Organize files by type with duplicate detection
- `file_cleaner.py`: Advanced file cleaning (old files, empty folders, etc.)
- `workflow_template.json`: Sample workflow configuration for file_cleaner.py

---

## File Organizer

Organize files by type with duplicate detection and custom configuration.

### Quick Start

```bash
# Preview what will be done
python file_organizer.py "C:\\Path\\To\\Folder" --dry-run

# Run with default settings
python file_organizer.py "C:\\Path\\To\\Folder"

# Interactive mode with custom categories
python file_organizer.py "C:\\Path\\To\\Folder" --interactive

# Use custom config
python file_organizer.py "C:\\Path\\To\\Folder" --config my_config.json

# Skip small files in duplicate check (e.g., skip 0-byte files)
python file_organizer.py "C:\\Path\\To\\Folder" --min-file-size 1
```

### Features

- ✅ File type organization with custom categories
- ✅ Duplicate detection and removal (MD5 hashing)
- ✅ Configurable file size threshold for duplicate checking
- ✅ Dry-run mode for safe preview
- ✅ Interactive confirmation
- ✅ JSON configuration support
- ✅ Detailed logging and operation history
- ✅ Handle file naming conflicts
- ✅ Preserve system/hidden files

### Configuration Options

#### Minimum File Size for Duplicates

By default, files smaller than 1 byte (i.e., empty files) are skipped during duplicate detection to avoid false positives. You can customize this:

```bash
# Skip files smaller than 100 bytes
python file_organizer.py "C:\\Path\\To\\Folder" --min-file-size 100

# Skip files smaller than 1KB
python file_organizer.py "C:\\Path\\To\\Folder" --min-file-size 1024
```

Or set in `file_organizer_config.json`:
```json
{
  "min_file_size_bytes": 1
}
```

---

## File Cleaner

Selective file cleanup with interactive menu or automated workflows.

### Quick Start

```bash
# Interactive mode (default)
python file_cleaner.py "C:\\Users\\...\\Downloads"

# Remove old files
python file_cleaner.py "C:\\Users\\...\\Downloads" --recursive --days 30

# Execute workflow
python file_cleaner.py "C:\\Users\\...\\Downloads" --workflow workflow.json

# Clean temporary files
python file_cleaner.py "C:\\Users\\...\\Downloads" --operation clean_temp --recursive
```

### Available Operations

1. **Remove Old Files** - Delete files older than X days
2. **Delete Empty Folders** - Remove directories with no content
3. **Clean Temporary Files** - Remove `.tmp`, `.cache`, `.bak`, `~*` files
4. **Identify Large Files** - List/optionally delete files over X size
5. **Clean Log Files** - Remove old logs (e.g., `*.log` older than X days)
6. **Clean Download Folder** - Remove partial/corrupted downloads (`.crdownload`, `.part`)
7. **Clean Thumbnail Caches** - Remove `.thumb`, `.preview`, `.DS_Store`
8. **Find Duplicates (Recursive)** - Duplicate detection across all subdirectories
9. **Load Workflow** - Execute pre-configured JSON workflow

### Features

- ✅ Multiple cleaning operations
- ✅ Interactive menu system
- ✅ Automated workflows via JSON
- ✅ Dry-run mode (always on by default)
- ✅ Detailed JSON logging
- ✅ Per-operation configuration
- ✅ Recursive or top-level scanning
- ✅ File type filters and exclusions
- ✅ Preserve system folders (`.git`, `node_modules`, etc.)

### Workflow Configuration

Create automated cleanup routines with `workflow.json`:

```json
{
  "description": "Monthly cleanup routine",
  "dry_run": true,
  "recursive": false,
  "operations": [
    {
      "type": "remove_old_files",
      "directory": ".",
      "days": 30,
      "extensions": [".pdf", ".zip", ".exe"],
      "patterns": ["keep_*"]
    },
    {
      "type": "delete_empty_folders",
      "directory": ".",
      "recursive": true
    },
    {
      "type": "clean_temporary_files",
      "directory": ".",
      "recursive": true,
      "patterns": [".tmp", ".cache", "~*", ".bak"]
    }
  ]
}
```

**Workflow Features:**
- Per-operation configuration
- Extension filters (include/exclude)
- Pattern matching (glob)
- Global `dry_run` flag
- Global `recursive` flag (can override per operation)

### CLI Options

```bash
python file_cleaner.py /path/to/folder
  --workflow PATH          # Load workflow JSON file
  --operation NAME         # Execute operation directly (skip menu)
  --dry-run, -n         # Preview changes without modifying files
  --recursive, -r         # Recursive scan of directories
  --force                 # Skip confirmation prompts (DANGEROUS)
  --verbose, -v           # Show detailed output
```

### Operation Examples

```bash
# Interactive mode - select operations from menu
python file_cleaner.py "C:\\Downloads"

# Clean old files (older than 30 days)
python file_cleaner.py "C:\\Downloads" --recursive

# Execute workflow
python file_cleaner.py "C:\\Downloads" --workflow cleanup.json

# Clean temporary files only
python file_cleaner.py "C:\\Downloads" --operation clean_temp --recursive

# Find large files (>100 MB)
python file_cleaner.py "C:\\Downloads" --operation large_files --recursive
# (Interactive: will ask if you want to delete them)

# Remove empty folders recursively
python file_cleaner.py "C:\\Projects" --operation delete_empty_folders --recursive
```

---

## Safety

### File Organizer
- Always run with `--dry-run` first to preview changes
- Use `--interactive` mode to confirm actions
- Check logs in `logs/` subfolder for operation history

### File Cleaner
- **Dry-run is always ON by default** for safety
- Always review what will be deleted before confirming
- Check logs in `logs/` subfolder for operation history
- Use `--force` flag only if absolutely sure
- Preserve important folders (`.git`, `.venv`, `node_modules`, etc.)

---

## File Structure

```
b_file_tools/
├── file_organizer.py            # File organization tool
├── file_organizer_config.json  # Default organizer configuration
├── file_cleaner.py            # Advanced file cleaning tool
├── workflow_template.json       # Sample workflow for cleaner
├── README.md                  # This file
└── logs/                     # Created at runtime
    ├── file_organizer_log_*.json
    └── cleaner_log_*.json
```

---

## Future Enhancements (Phase 2+)

### Planned Features
- LLM-powered document parsing and categorization
- Intelligent file renaming based on content
- Content-aware deduplication
- Semantic folder restructuring
- Screenshot organization (by date/month)
- Document fragmentation detection and merging
- Misplaced file detection

### Architecture Vision
These tools are designed to be modular and eventually combined under a single orchestrator with:
- Unified configuration
- Cross-tool workflows
- LLM integration for intelligent decluttering
- Local-only processing for privacy
- Support for multi-modal LLMs (PDF → Markdown, etc.)
"""
