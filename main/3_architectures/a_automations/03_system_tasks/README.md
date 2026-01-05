# Module 03: System Tasks & Scheduling ⏰

Automate the background work that keeps your systems running. This module covers how to build reliable, self-monitoring scripts that run periodically.

## 🚀 Learning Path

1.  **`01_logging_pro.py`**: Stop printing and start logging. Learn how to track script events professionally with timestamps and severity levels.
2.  **`02_simple_scheduler.py`**: Build a core engine that executes functions at specific time intervals using a simple "while loop" pattern.
3.  **`03_health_monitor.py`**: Learn how to inspect the host system's health (disk space, memory) and return standardized status reports.
4.  **`04_monitoring_service.py`**: The full system. Combine logging, scheduling, and health checks into a single reusable Python Class.

## 📊 Monitoring Architecture

```mermaid
graph TD
    A[Monitor Service] --> B{Scheduler}
    B -->|Every 5s| C[Heartbeat]
    B -->|Every 60s| D[Disk Check]
    B -->|Every 1h| E[Log Cleanup]
    
    C --> F[Logger]
    D --> F
    E --> F
    
    F -->|Console| G[Human Admin]
    F -->|Disk| H[Audit Log File]
```

## 🛠️ Key Concepts

- **Professional Logging**: Using handlers, formatters, and severity levels.
- **Scheduling Logic**: Managing intervals and "Last Run" timestamps.
- **Resource Inspection**: Using `shutil` and `os` to monitor hardware limits.
- **System Resilience**: Handling individual task failures without crashing the whole service.

## 🎯 Challenges

Check the bottom of each file for a "Challenge" task to apply what you've learned!
