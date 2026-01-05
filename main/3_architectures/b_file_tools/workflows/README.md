# File Cleaner Workflow Examples

This directory contains pre-configured workflows for common cleanup tasks.

## Available Workflows

### `workflow.json`
**Default cleanup routine** - General purpose multi-step cleanup

- Remove old files (30 days)
- Clean temporary files
- Delete empty folders
- Clean download folder
- Clean thumbnails

**Use case:** Monthly routine cleanup

---

### `wf_cleanup_custom_a.json`
**Custom cleanup A** - Downloads-focused cleanup

- Remove old downloads (30 days)
- Clean temporary files

**Use case:** Quick Downloads folder maintenance

---

### `wf_cleanup_downloads.json`
**Downloads folder cleanup** - Comprehensive downloads cleaning

- Remove incomplete downloads
- Remove old downloads (60 days)
- Clean thumbnails

**Use case:** Heavy downloads folder cleanup

---

### `wf_cleanup_desktop.json`
**Desktop cleanup** - Desktop-focused cleaning

- Remove old desktop files (90 days)
- Clean temp files
- Find duplicates (recursive)

**Use case:** Desktop decluttering

---

## Workflow Structure

All workflows follow the enhanced DAG-based schema:

```json
{
  "name": "Workflow Name",
  "version": "1.0.0",
  "description": "What this workflow does",
  
  // Global settings
  "dry_run": true,
  "stop_on_error": false,
  
  "settings": {
    "recursive": true,
    "confirm_each_operation": false
  },
  
  // File categories (for filtering)
  "categories": {
    "Documents": { "extensions": [...] },
    "Images": { "extensions": [...] }
  },
  
  // Target specification
  "targets": {
    "include_directories": ["Downloads", "Desktop"],
    "exclude_directories": [".git", "node_modules"],
    "exclude_patterns": ["keep_*"]
  },
  
  // Operations with DAG dependencies
  "operations": [
    {
      "id": "op_01",
      "type": "operation_type",
      "depends_on": [],
      "targets": { ... },
      "config": { ... }
    }
  ]
}
```

## Creating Custom Workflows

1. **Copy an existing workflow** as template
2. **Rename with `wf_` prefix**
3. **Modify operations** as needed
4. **Add categories** for file filtering
5. **Set targets** (directories, patterns)
6. **Configure dependencies** using `depends_on`

## DAG (Directed Acyclic Graph)

Operations execute in dependency order:

```
op_01 (no deps)
    │
    ├─→ op_02 (depends on op_01)
    │
    └─→ op_03 (depends on op_01)
           │
           └─→ op_04 (depends on op_02, op_03)
```

**Benefits:**
- Operations run in correct order
- Can skip failed operations gracefully
- Easy to understand cleanup flow
- Future: parallel execution support

## Usage

```bash
# List available workflows
python file_cleaner.py . --list-workflows

# Run specific workflow
python file_cleaner.py . --workflow workflows/wf_cleanup_downloads.json

# Run default workflow
python file_cleaner.py . --workflow workflows/workflow.json
```

## Safety

- Always review workflow before running
- Use `dry_run: true` for preview
- Check `targets` section carefully
- Verify `exclude_patterns` protect important files
