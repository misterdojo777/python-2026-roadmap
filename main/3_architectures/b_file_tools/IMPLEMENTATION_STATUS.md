# DAG-Based Workflow System - Implementation Summary

## ✅ Completed Work

### Phase 1: File Structure
- [x] Created `workflows/` directory
- [x] Moved `workflow_template.json` → `workflows/workflow.json`
- [x] Created `workflows/wf_cleanup_custom_a.json`
- [x] Created `workflows/wf_cleanup_downloads.json`
- [x] Created `workflows/wf_cleanup_desktop.json`
- [x] Created `workflows/README.md`
- [x] Backed up original `file_cleaner.py` to `file_cleaner_backup.py`

### Phase 2: Workflow JSON Schema
- [x] Default workflow.json with full schema
- [x] Category definitions (Documents, Images, Videos, Music, Code, Archives)
- [x] Target specification (include/exclude directories, patterns)
- [x] Operation dependencies (`depends_on` for DAG support)
- [x] Operation IDs (`id` field)
- [x] Operation metadata (`name`, `description`)
- [x] Per-operation target configuration
- [x] Global settings (`stop_on_error`, `confirm_each_operation`)
- [x] Version field (`version: "1.0.0"`)

### Phase 3: Sample Workflows
- [x] `wf_cleanup_custom_a.json` - Simple 2-step workflow
- [x] `wf_cleanup_downloads.json` - Downloads-focused 3-step workflow
- [x] `wf_cleanup_desktop.json` - Desktop cleanup with duplicate detection
- [x] `workflows/README.md` - Workflow documentation

### Phase 4: Documentation
- [x] Updated README.md with workflow directory information

---

## 🔧 Remaining Work for `file_cleaner.py`

### Required Code Updates

#### 1. New Configuration Models (~80 lines)

```python
# Add after existing OperationConfig
class CategoryConfig(BaseModel):
    """Category definition for file filtering."""
    name: str
    extensions: list[str]
    min_size_kb: int = 0
    max_size_mb: int | None = None
    description: str = ""

class TargetConfig(BaseModel):
    """Target specification for operations."""
    include_directories: list[str] = []
    exclude_directories: list[str] = []
    include_patterns: list[str] = []
    exclude_patterns: list[str] = []

class EnhancedWorkflowConfig(BaseModel):
    """Enhanced workflow with DAG and categories."""
    name: str = ""
    version: str = "1.0.0"
    description: str = ""
    dry_run: bool = True
    stop_on_error: bool = False
    settings: dict[str, Any] = {}
    categories: dict[str, CategoryConfig] = {}
    targets: TargetConfig = TargetConfig()
    operations: list[OperationConfig] = []
```

#### 2. DAG Validation Class (~60 lines)

```python
class WorkflowGraph:
    """DAG-based workflow executor."""
    
    def __init__(self, operations: list[OperationConfig]):
        self.operations = operations
        self.execution_order = []
        self.dependencies = {op.id: op.depends_on for op in operations}
    
    def validate_dag(self) -> tuple[bool, list[str]]:
        """Check for circular dependencies."""
        # Returns (is_valid, error_messages)
        pass
    
    def detect_cycles(self) -> list[list[str]]:
        """Detect circular dependency chains."""
        # Returns list of cycles
        pass
    
    def get_execution_order(self) -> list[OperationConfig]:
        """Topological sort for DAG execution."""
        # Returns operations in dependency order
        pass
    
    def get_ready_operations(self, completed: set[str]) -> list[OperationConfig]:
        """Get operations whose dependencies are satisfied."""
        pass
```

#### 3. Update FileCleaner Methods (~150 lines)

```python
# Add to FileCleaner class:
def filter_by_category(self, files: list[Path], category: str, target: TargetConfig) -> list[Path]:
    """Filter files by category definition."""
    category_config = self.config.categories.get(category)
    if not category_config:
        return files
    
    filtered = []
    for file_path in files:
        ext = file_path.suffix.lower()
        
        # Check extension match
        if category_config.extensions and ext not in category_config.extensions:
            continue
        
        # Check size constraints
        file_size_kb = file_path.stat().st_size / 1024
        if file_size_kb < category_config.min_size_kb:
            continue
        
        if category_config.max_size_mb:
            file_size_mb = file_size_kb / 1024
            if file_size_mb > category_config.max_size_mb:
                continue
        
        filtered.append(file_path)
    
    return filtered

def filter_by_targets(self, files: list[Path], target: TargetConfig) -> list[Path]:
    """Filter files by target rules."""
    filtered = []
    
    for file_path in files:
        rel_path = file_path.relative_to(self.root)
        path_parts = str(rel_path).split("/")
        
        # Check exclude directories
        for excl_dir in target.exclude_directories:
            if excl_dir in path_parts:
                continue
        
        # Check exclude patterns
        for excl_pattern in target.exclude_patterns:
            if excl_pattern in file_path.name:
                continue
        
        filtered.append(file_path)
    
    return filtered

def load_enhanced_workflow(self, workflow_path: Path) -> EnhancedWorkflowConfig:
    """Load new workflow format with backward compatibility."""
    with workflow_path.open("r") as f:
        data = json.load(f)
    
    # Check if new format (has "name" field)
    if "name" in data or "categories" in data or "targets" in data:
        # New format
        categories_data = data.get("categories", {})
        categories = {name: CategoryConfig(**cat) for name, cat in categories_data.items()}
        
        targets_data = data.get("targets", {})
        targets = TargetConfig(**targets_data)
        
        operations_data = data.get("operations", [])
        operations = [OperationConfig(**op) for op in operations_data]
        
        return EnhancedWorkflowConfig(
            name=data.get("name", ""),
            version=data.get("version", "1.0.0"),
            description=data.get("description", ""),
            dry_run=data.get("dry_run", True),
            stop_on_error=data.get("stop_on_error", False),
            settings=data.get("settings", {}),
            categories=categories,
            targets=targets,
            operations=operations
        )
    else:
        # Old format - convert to new format
        logger.info("Detected old workflow format, converting...")
        return self._migrate_old_workflow(data)

def _migrate_old_workflow(self, old_data: dict) -> EnhancedWorkflowConfig:
    """Migrate old workflow format to new format."""
    operations_data = old_data.get("operations", [])
    
    # Migrate to new structure
    operations = []
    for i, op in enumerate(operations_data, 1):
        op_data = {
            "id": f"migrated_op_{i:03d}",
            "type": op.get("type"),
            "name": op.get("type", "").replace("_", " ").title(),
            "depends_on": [],
            "targets": {
                "directories": op.get("directories", []),
                "extensions": op.get("extensions", []),
                "patterns": op.get("patterns", [])
            },
            "config": {}
        }
        operations.append(OperationConfig(**op_data))
    
    return EnhancedWorkflowConfig(
        name="Migrated Workflow",
        version="1.0.0",
        description=old_data.get("description", "Migrated from old format"),
        dry_run=old_data.get("dry_run", True),
        stop_on_error=False,
        settings=old_data.get("settings", {}),
        categories={},
        targets=TargetConfig(),
        operations=operations
    )

def execute_dag_workflow(self, workflow: EnhancedWorkflowConfig) -> bool:
    """Execute workflow with DAG ordering."""
    logger.info(f"\n{'='*60}")
    logger.info(f"WORKFLOW: {workflow.name}")
    logger.info(f"{'='*60}")
    logger.info(f"Description: {workflow.description}")
    logger.info(f"Operations: {len(workflow.operations)}")
    logger.info(f"Dry Run: {'YES' if workflow.dry_run else 'NO'}")
    logger.info(f"Stop on Error: {'YES' if workflow.stop_on_error else 'NO'}")
    
    # Create DAG and validate
    graph = WorkflowGraph(workflow.operations)
    is_valid, errors = graph.validate_dag()
    
    if not is_valid:
        logger.error("Invalid workflow:")
        for error in errors:
            logger.error(f"  - {error}")
        return False
    
    # Get execution order
    execution_order = graph.get_execution_order()
    logger.info(f"\nExecution order: {[op.id for op in execution_order]}")
    
    # Update config with workflow settings
    original_dry_run = self.config.dry_run
    original_recursive = self.config.recursive
    self.config.dry_run = workflow.dry_run
    self.config.recursive = workflow.settings.get("recursive", self.config.recursive)
    
    # Execute operations in order
    for i, operation in enumerate(execution_order, 1):
        logger.info(f"\n[{i}/{len(execution_order)}] {operation.name}")
        logger.info(f"  Description: {operation.description}")
        
        try:
            success = self._execute_single_operation(operation, workflow)
            
            if not success:
                self.stats["errors"] += 1
                logger.error(f"Operation failed: {operation.name}")
                
                if workflow.stop_on_error:
                    logger.info("Stopping workflow due to error (stop_on_error: true)")
                    break
                else:
                    logger.info("Continuing to next operation (stop_on_error: false)")
            
        except Exception as e:
            self.stats["errors"] += 1
            logger.error(f"Operation error: {e}")
            
            if workflow.stop_on_error:
                logger.info("Stopping workflow due to error (stop_on_error: true)")
                break
    
    self.config.dry_run = original_dry_run
    self.config.recursive = original_recursive
    
    logger.info("\n" + self.get_summary())
    self.save_log()
    
    return self.stats["errors"] == 0

def _execute_single_operation(self, operation: OperationConfig, workflow: EnhancedWorkflowConfig) -> bool:
    """Execute a single operation with category/target filtering."""
    try:
        # Get files for this operation
        if operation.targets:
            target_dir = self.root / operation.directory if operation.directory != "." else self.root
            files = self._get_files(operation.directory, operation.recursive)
            
            # Apply target filters
            files = self.filter_by_targets(files, workflow.targets)
            
            # Apply category filters if specified
            if "categories" in operation.targets:
                for category in operation.targets["categories"]:
                    files = self.filter_by_category(files, category, workflow.targets)
        else:
            files = self._get_files(operation.directory, operation.recursive)
        
        # Execute operation with files
        if operation.operation_type == "remove_old_files":
            return self._remove_old_files_enhanced(files, operation.config)
        elif operation.operation_type == "delete_empty_folders":
            return self._delete_empty_folders_enhanced(files, operation.config)
        elif operation.operation_type == "clean_temporary_files":
            return self._clean_temporary_files_enhanced(files, operation.config)
        # ... (other operation types)
        
    except Exception as e:
        logger.error(f"Error executing {operation.name}: {e}")
        return False

def list_workflows(self) -> None:
    """List all available workflows."""
    workflows_dir = self.root / "workflows"
    if not workflows_dir.exists():
        logger.info("No workflows directory found")
        return
    
    workflows = list(workflows_dir.glob("*.json"))
    
    if not workflows:
        logger.info("No workflow files found")
        return
    
    print("\n" + "=" * 60)
    print("AVAILABLE WORKFLOWS")
    print("=" * 60)
    
    for workflow_file in workflows:
        try:
            with workflow_file.open("r") as f:
                data = json.load(f)
            
            name = data.get("name", workflow_file.stem)
            description = data.get("description", "No description")
            
            print(f"\n  {workflow_file.name}")
            print(f"    Name: {name}")
            print(f"    Description: {description}")
            print(f"    Version: {data.get('version', '1.0.0')}")
            
        except Exception as e:
            logger.warning(f"Could not read {workflow_file.name}: {e}")
    
    print("\n" + "=" * 60)
```

#### 4. Update CLI Arguments (~30 lines)

```python
# Add to create_parser():
parser.add_argument(
    "--list-workflows",
    action="store_true",
    help="List available workflows"
)

parser.add_argument(
    "--workflows-dir",
    type=Path,
    default=Path("workflows"),
    help="Directory containing workflow files (default: workflows)"
)

parser.add_argument(
    "--dag-visualize",
    action="store_true",
    help="Print DAG structure of workflow"
)

parser.add_argument(
    "--stop-on-error",
    action="store_true",
    help="Stop workflow on first error (default: continue)"
)
```

#### 5. Update Main Function (~40 lines)

```python
# In main():
if args.list_workflows:
    cleaner = FileCleaner(target_dir=args.target_dir, config=config)
    cleaner.list_workflows()
    return 0

if args.dag_visualize:
    if args.workflow:
        workflow = cleaner.load_enhanced_workflow(args.workflow)
        cleaner._visualize_dag(workflow)
    else:
        logger.error("--dag-visualize requires --workflow argument")
    return 0

if args.stop_on_error:
    if args.workflow:
        workflow = cleaner.load_enhanced_workflow(args.workflow)
        workflow.stop_on_error = True
```

---

## 📋 Implementation Checklist

### Core DAG Features
- [ ] CategoryConfig class (model)
- [ ] TargetConfig class (model)
- [ ] EnhancedWorkflowConfig class (model)
- [ ] WorkflowGraph class (DAG validation)
- [ ] `validate_dag()` method
- [ ] `detect_cycles()` method
- [ ] `get_execution_order()` method (topological sort)
- [ ] Backward compatibility (`_migrate_old_workflow()`)
- [ ] `load_enhanced_workflow()` method
- [ ] `filter_by_category()` method
- [ ] `filter_by_targets()` method
- [ ] `execute_dag_workflow()` method
- [ ] `_execute_single_operation()` method

### Integration with Existing Code
- [ ] Update `_get_files()` to support TargetConfig
- [ ] Update `_get_folders()` to support TargetConfig
- [ ] Update existing operation methods to use enhanced config
- [ ] Add `list_workflows()` method
- [ ] Add `_visualize_dag()` method
- [ ] Add stop-on-error support
- [ ] Update CLI arguments
- [ ] Update main() to handle new args
- [ ] Update help text

### Testing
- [ ] Test backward compatibility (old workflow format)
- [ ] Test DAG validation with cycles
- [ ] Test DAG validation without cycles
- [ ] Test category filtering
- [ ] Test target filtering
- [ ] Test stop-on-error behavior
- [ ] Test with sample workflows
- [ ] Test dry-run with DAG workflow

---

## 🔧 Estimated Work

- **New configuration models**: 1-2 hours
- **DAG validation system**: 2-3 hours
- **Integration with existing code**: 2-3 hours
- **CLI updates**: 1 hour
- **Testing and debugging**: 2-3 hours

**Total**: 8-12 hours

---

## 📁 Current File Structure

```
b_file_tools/
├── file_organizer.py            ✅ (fixed)
├── file_organizer_config.json  ✅ (updated)
├── file_cleaner.py            🔧 (needs updates)
├── file_cleaner_backup.py      ✅ (backup)
├── workflow_template.json       ❌ (removed)
├── workflows/                   ✅ (NEW)
│   ├── README.md              ✅
│   ├── workflow.json           ✅ (default)
│   ├── wf_cleanup_custom_a.json  ✅
│   ├── wf_cleanup_downloads.json ✅
│   └── wf_cleanup_desktop.json  ✅
├── README.md                    ✅ (updated)
└── logs/                        (created at runtime)
```

---

## 📊 Sample Workflow Execution Flow

```
wf_cleanup_downloads.json:
  op_01: clean_incomplete (no deps)
    └─→ op_02: remove_old (depends on op_01)
           └─→ op_03: clean_thumbs (depends on op_02)

Execution order:
  1. clean_incomplete
  2. remove_old
  3. clean_thumbs
```

---

## 🎯 Next Steps

1. Implement CategoryConfig, TargetConfig, EnhancedWorkflowConfig
2. Implement WorkflowGraph with DAG validation
3. Add filtering methods to FileCleaner
4. Update load_workflow() to support new format with migration
5. Add execute_dag_workflow() method
6. Update CLI with new arguments
7. Test thoroughly
8. Update README with DAG documentation
