#!/usr/bin/env python3
"""
Task Manager - Main Entry Point
===============================

Production-ready task management CLI.

This demonstrates proper Python project structure:
- Package organization (task_manager/)
- Separation of concerns (models, storage, CLI)
- Type safety
- Error handling
- Testability

Usage:
    python main.py add "Task description" --priority high
    python main.py list
    python main.py complete 1
    python main.py delete 2

Or install and run:
    pip install -e .
    task-manager add "My task"
"""

import sys

from task_manager.cli import main

if __name__ == "__main__":
    sys.exit(main())
