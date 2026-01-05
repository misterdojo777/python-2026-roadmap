"""
Data Processing 04: The ETL Service
===================================

Final boss: A reusable, Object-Oriented ETL service that can 
handle multiple sources and provide aggregation reports.

Features:
- **Clean Architecture**: Separation of Extract, Transform, and Load
- **Generic Handling**: Works with lists of dictionaries
- **Aggregation**: Built-in simple analytics (grouping, counting)
- **Error Resilient**: Doesn't crash on a single bad row
"""

import logging
from typing import List, Dict, Any, Callable

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

class DataPipelineService:
    """A production-ready service for data transformation pipelines."""
    
    def __init__(self):
        self.data: List[Dict[str, Any]] = []
        self.stats = {"processed": 0, "errors": 0}

    def extract_from_list(self, raw_data: List[Dict[str, Any]]):
        """Extracts data from a raw list."""
        self.data = raw_data
        logger.info(f"Extracted {len(raw_data)} records.")

    def transform(self, transform_func: Callable[[Dict[str, Any]], Dict[str, Any]]):
        """Applies a transformation function to all records."""
        transformed = []
        for record in self.data:
            try:
                transformed.append(transform_func(record))
                self.stats["processed"] += 1
            except Exception as e:
                logger.error(f"Transformation error: {e}")
                self.stats["errors"] += 1
        
        self.data = transformed

    def aggregate_by(self, key: str) -> Dict[str, int]:
        """Returns a count of records grouped by a specific key."""
        report = {}
        for record in self.data:
            val = str(record.get(key, "Unknown"))
            report[val] = report.get(val, 0) + 1
        return report

if __name__ == "__main__":
    # 1. Setup Data
    raw_data = [
        {"name": "Alice", "dept": "Engineering", "salary": 90000},
        {"name": "Bob", "dept": "Sales", "salary": 70000},
        {"name": "Charlie", "dept": "Engineering", "salary": 95000},
        {"name": "Dave", "dept": "HR", "salary": 60000},
    ]

    # 2. Initialize Service
    pipeline = DataPipelineService()
    pipeline.extract_from_list(raw_data)

    # 3. Simple Transform: Add a 'tax' field
    def add_tax(rec):
        rec["tax"] = rec["salary"] * 0.2
        return rec

    pipeline.transform(add_tax)

    # 4. Generate Aggregation Report
    dept_report = pipeline.aggregate_by("dept")
    
    print("\n--- Department Distribution ---")
    for dept, count in dept_report.items():
        print(f"{dept}: {count} employees")

    print(f"\nTotal Processed: {pipeline.stats['processed']}")

# FINAL CHALLENGE: Create a new method 'get_total_salary' that sums up 
# the salary of all employees in the current data.
