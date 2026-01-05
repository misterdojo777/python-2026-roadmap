"""
System Tasks 04: The Monitoring Service
=======================================

Final boss: A complete Monitoring Service that combines
Logging, Scheduling, and Health Checks into a production-ready system.

Features:
- **Service Class**: Encapsulates the entire monitoring lifecycle
- **Graceful Error Handling**: If a task fails, the service keeps running
- **Dynamic Scheduling**: Tasks can have different intervals
- **Operational Visibility**: Clear logging of all system events
"""

import logging
import time
from datetime import datetime, timedelta
from typing import Callable
from pathlib import Path

# We reuse the concepts from file 01, 02, and 03
class MonitorService:
    def __init__(self, log_file: str = "logs/system.log"):
        self.logger = self._setup_logger(log_file)
        self.tasks = []
        self.is_running = False

    def _setup_logger(self, log_file: str) -> logging.Logger:
        logger = logging.getLogger("MonitorService")
        logger.setLevel(logging.INFO)
        fmt = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        
        # File handler only for this demo
        Path(log_file).parent.mkdir(exist_ok=True)
        fh = logging.FileHandler(log_file)
        fh.setFormatter(fmt)
        logger.addHandler(fh)
        
        # Stream handler for console
        sh = logging.StreamHandler()
        sh.setFormatter(fmt)
        logger.addHandler(sh)
        return logger

    def add_task(self, name: str, interval: int, action: Callable):
        self.tasks.append({
            "name": name,
            "interval": interval,
            "action": action,
            "last_run": datetime.min
        })
        self.logger.info(f"Registered task: {name} (every {interval}s)")

    def start(self, duration: int = 20):
        self.logger.info("Service starting...")
        self.is_running = True
        end_time = datetime.now() + timedelta(seconds=duration)
        
        try:
            while self.is_running and datetime.now() < end_time:
                for task in self.tasks:
                    if datetime.now() >= task["last_run"] + timedelta(seconds=task["interval"]):
                        try:
                            self.logger.info(f"Executing: {task['name']}")
                            task["action"]()
                            task["last_run"] = datetime.now()
                        except Exception as e:
                            self.logger.error(f"Task '{task['name']}' failed: {e}")
                
                time.sleep(1)
        finally:
            self.logger.info("Service shutting down.")

if __name__ == "__main__":
    # Define our monitoring actions
    def check_internet():
        # Simulated check
        pass

    service = MonitorService()
    
    # Register our tasks
    service.add_task("Connectivity Check", 10, check_internet)
    service.add_task("Heartbeat", 5, lambda: None)

    # Run the service
    service.start(duration=20)

# FINAL CHALLENGE: Update 'start' to use a try/except block that 
# catches KeyboardInterrupt (Ctrl+C) for a cleaner shutdown.
