"""
System Tasks 03: Health Monitor
===============================

A good automation tool monitors itself and the system it's running on. 
We'll check disk space and memory to ensure the system is "Healthy".

Concepts:
- Using `shutil.disk_usage()`
- Percentages and rounding
- Thresholds (Warning vs Critical)
- Returning a "Health Status" object
"""

import shutil
from pathlib import Path
from dataclasses import dataclass

@dataclass
class HealthReport:
    """A standard format for health check results."""
    is_healthy: bool
    status_code: str # "OK", "WARNING", "CRITICAL"
    message: str

def check_disk_space(path: str | Path = "/", threshold_percent: float = 90.0) -> HealthReport:
    """Checks if disk usage is below the given threshold."""
    total, used, free = shutil.disk_usage(path)
    percent_used = (used / total) * 100
    
    if percent_used >= threshold_percent:
        return HealthReport(
            is_healthy=False,
            status_code="CRITICAL",
            message=f"Disk space is dangerously low: {percent_used:.1f}% used."
        )
    elif percent_used >= (threshold_percent - 15): # Warning zone
        return HealthReport(
            is_healthy=True,
            status_code="WARNING",
            message=f"Disk space is filling up: {percent_used:.1f}% used."
        )
    else:
        return HealthReport(
            is_healthy=True,
            status_code="OK",
            message=f"Disk space OK: {percent_used:.1f}% used."
        )

if __name__ == "__main__":
    print("--- Running Health Check ---")
    
    # Check the current drive
    report = check_disk_space(".")
    
    print(f"Status: {report.status_code}")
    print(f"Details: {report.message}")
    
    if not report.is_healthy:
        print("🚨 ACTION REQUIRED: Free up some space!")
    else:
        print("✅ System is running within safe limits.")

    # CHALLENGE: Create a new function that checks if a specific 
    # folder (like 'logs/') has more than 10 files.
