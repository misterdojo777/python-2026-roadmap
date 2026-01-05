"""
Data Pipeline Automation - Modular Structure
============================================

A production ETL pipeline demonstrating:
- Extract, Transform, Load pattern
- Error handling and logging
- Configuration management
- Monitoring and metrics
"""

from .config import PipelineConfig
from .engine import AutomationPipeline
from .models import SalesRecord

__version__ = "1.0.0"

__all__ = [
    "PipelineConfig",
    "AutomationPipeline",
    "SalesRecord"
]

