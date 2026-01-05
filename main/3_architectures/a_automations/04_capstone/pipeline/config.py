"""
Capstone: Pipeline Configuration
===============================

We use Pydantic (from Layer 2) to ensure our automation 
has all the required paths and settings.
"""

from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings

class PipelineConfig(BaseSettings):
    """Configuration for the Automated Data Pipeline."""
    input_dir: Path = Path("data/input")
    output_dir: Path = Path("data/output")
    archive_dir: Path = Path("data/archive")
    log_file: Path = Path("logs/pipeline.log")
    
    retention_days: int = Field(default=30, ge=1)
    
    class Config:
        env_prefix = "PIPELINE_"
