"""
Capstone: Pipeline Engine
========================

The main logic that orchestrates the Extract, Transform, 
and Load steps using our modular tasks and models.
"""

import csv
import json
import logging
from pathlib import Path
from .config import PipelineConfig
from .models import SalesRecord
from .tasks import archive_csv_files, run_system_check, cleanup_old_archives

logger = logging.getLogger("Pipeline.Engine")

class AutomationPipeline:
    def __init__(self, config: PipelineConfig):
        self.config = config
        self.stats = {"valid": 0, "errors": 0}

    def run(self):
        """Executes the full pipeline lifecycle."""
        logger.info("Starting Capstone Automation Pipeline...")
        
        # 1. Health Check
        if not run_system_check(self.config.output_dir):
            return

        # 2. Extract & Transform
        input_files = list(self.config.input_dir.glob("*.csv"))
        logger.info(f"Found {len(input_files)} CSV files to process.")
        
        for file_path in input_files:
            self._process_single_file(file_path)

        # 3. Archive
        archived = archive_csv_files(self.config.input_dir, self.config.archive_dir)
        logger.info(f"Archived {archived} files.")

        # 4. Cleanup
        cleaned = cleanup_old_archives(self.config.archive_dir, self.config.retention_days)
        logger.info(f"Cleanup complete. Removed {cleaned} old archives.")

    def _process_single_file(self, file_path: Path):
        """Reads CSV, validates with Pydantic, and saves as JSON."""
        logger.info(f"Processing: {file_path.name}")
        valid_records = []
        
        with file_path.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    record = SalesRecord(**row)
                    valid_records.append(record.model_dump())
                    self.stats["valid"] += 1
                except Exception as e:
                    logger.error(f"Validation error in {file_path.name}: {e}")
                    self.stats["errors"] += 1
        
        # Save output
        if valid_records:
            output_name = file_path.with_suffix(".json").name
            dest = self.config.output_dir / output_name
            self.config.output_dir.mkdir(parents=True, exist_ok=True)
            dest.write_text(json.dumps(valid_records, indent=2))
