"""
Capstone: Main Demo
==================

The entry point for our Automated Data Pipeline.
This script sets up a demo environment and runs the pipeline.
"""

import logging
from pathlib import Path
from pipeline.config import PipelineConfig
from pipeline.engine import AutomationPipeline

# 1. Setup Logging
logging.basicConfig(level=logging.INFO, format='%(name)s - %(levelname)s - %(message)s')

def run_demo():
    """Sets up a mock environment and executes the pipeline."""
    base_dir = Path("capstone_demo")
    
    # 2. Configure the Pipeline
    config = PipelineConfig(
        input_dir=base_dir / "input",
        output_dir=base_dir / "output",
        archive_dir=base_dir / "archive",
        log_file=base_dir / "logs" / "pipeline.log"
    )
    
    # 3. Create mock input data
    config.input_dir.mkdir(parents=True, exist_ok=True)
    demo_csv = config.input_dir / "sales_jan.csv"
    demo_csv.write_text(
        "date,product,quantity,price,customer\n"
        "2024-01-01,Laptop,1,1200.0,Alice\n"
        "2024-01-02,Mouse,2,25.0,Bob\n"
        "2024-01-02,Laptop,1,1200.0,Charlie"
    )
    
    # 4. Initialize and Run
    pipeline = AutomationPipeline(config)
    pipeline.run()
    
    print("\n✅ Demo Complete! Check the 'capstone_demo' folder for output.")
    
    # Optional: cleanup
    # shutil.rmtree(base_dir)

if __name__ == "__main__":
    run_demo()
