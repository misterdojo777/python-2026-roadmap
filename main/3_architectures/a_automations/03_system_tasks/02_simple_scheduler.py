"""
System Tasks 02: Simple Scheduler
==================================

Running a script once is easy. Running it every 10 seconds 
reliably requires a "Scheduler" pattern.

Concepts:
- The infinite loop (`while True`)
- Timing with `time.sleep()`
- Task objects (wrapping functions)
- Tracking "Last Run" time
"""

import time
from datetime import datetime, timedelta
from typing import Callable

class SimpleTask:
    """A simple container for a scheduled job."""
    def __init__(self, name: str, action: Callable, interval_seconds: int):
        self.name = name
        self.action = action
        self.interval = interval_seconds
        self.last_run = datetime.min # Way in the past

def run_scheduler(tasks: list[SimpleTask], duration_seconds: int = 30):
    """A basic scheduler that runs for a fixed duration (for demo)."""
    start_time = datetime.now()
    end_time = start_time + timedelta(seconds=duration_seconds)
    
    print(f"--- Scheduler Started at {start_time.strftime('%H:%M:%S')} ---")
    
    while datetime.now() < end_time:
        for task in tasks:
            # Check if it's time to run
            if datetime.now() >= task.last_run + timedelta(seconds=task.interval):
                print(f"[{datetime.now().strftime('%H:%M:%S')}] Running Task: {task.name}")
                task.action()
                task.last_run = datetime.now()
                
        # Sleep for a bit to avoid maxing out the CPU
        time.sleep(1)

if __name__ == "__main__":
    # Define some dummy actions
    def check_email():
        print("   📧 Checking inbox...")

    def heartbeat():
        print("   💓 System is alive.")

    # Create the task list
    my_tasks = [
        SimpleTask("Heartbeat", heartbeat, 5),     # Every 5s
        SimpleTask("Email Check", check_email, 12), # Every 12s
    ]

    # Run it for 30 seconds
    run_scheduler(my_tasks, duration_seconds=30)
    
    print("--- Scheduler Finished ---")

    # CHALLENGE: Add a task that runs every 3 seconds and prints a random number.
