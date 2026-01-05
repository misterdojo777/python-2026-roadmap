"""
CLI Interface
=============

Command-line interface for task management using argparse.

Key concepts:
- Argparse subcommands
- Error handling and user feedback
- Clean command structure
"""

import argparse
import sys
from pathlib import Path

from task_manager.exceptions import TaskError
from task_manager.models import Priority, Status
from task_manager.storage import TaskStorage


class TaskManagerCLI:
    """Command-line interface for task manager."""

    def __init__(self, storage_path: Path | str = "tasks.json") -> None:
        """Initialize CLI with storage."""
        self.storage = TaskStorage(storage_path)

    def run(self, args: list[str] | None = None) -> int:
        """
        Run CLI with given arguments.

        Args:
            args: Command-line arguments (defaults to sys.argv)

        Returns:
            Exit code (0 for success, 1 for error)
        """
        parser = self._create_parser()
        parsed_args = parser.parse_args(args)

        # If no command given, show help
        if not hasattr(parsed_args, "func"):
            parser.print_help()
            return 0

        try:
            # Execute command
            parsed_args.func(parsed_args)
            return 0
        except TaskError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
        except Exception as e:
            print(f"Unexpected error: {e}", file=sys.stderr)
            return 1

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create argument parser with subcommands."""
        parser = argparse.ArgumentParser(
            description="Task Manager - Manage your tasks from the command line",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  %(prog)s add "Write documentation" --priority high
  %(prog)s list
  %(prog)s list --status pending
  %(prog)s complete 1
  %(prog)s delete 2
            """,
        )

        subparsers = parser.add_subparsers(title="commands", dest="command")

        # Add command
        add_parser = subparsers.add_parser("add", help="Add a new task")
        add_parser.add_argument("title", help="Task description")
        add_parser.add_argument(
            "--priority",
            "-p",
            choices=["low", "medium", "high"],
            default="medium",
            help="Task priority (default: medium)",
        )
        add_parser.set_defaults(func=self.cmd_add)

        # List command
        list_parser = subparsers.add_parser("list", help="List tasks")
        list_parser.add_argument(
            "--status",
            "-s",
            choices=["pending", "completed"],
            help="Filter by status",
        )
        list_parser.set_defaults(func=self.cmd_list)

        # Complete command
        complete_parser = subparsers.add_parser("complete", help="Mark task as completed")
        complete_parser.add_argument("id", type=int, help="Task ID to complete")
        complete_parser.set_defaults(func=self.cmd_complete)

        # Delete command
        delete_parser = subparsers.add_parser("delete", help="Delete a task")
        delete_parser.add_argument("id", type=int, help="Task ID to delete")
        delete_parser.set_defaults(func=self.cmd_delete)

        # Show command
        show_parser = subparsers.add_parser("show", help="Show task details")
        show_parser.add_argument("id", type=int, help="Task ID to show")
        show_parser.set_defaults(func=self.cmd_show)

        return parser

    def cmd_add(self, args: argparse.Namespace) -> None:
        """Add new task."""
        priority = Priority(args.priority)
        task = self.storage.add_task(args.title, priority)
        print(f"✓ Added task #{task.id}: {task.title}")

    def cmd_list(self, args: argparse.Namespace) -> None:
        """List tasks."""
        status_filter = Status(args.status) if args.status else None
        tasks = self.storage.list_tasks(status=status_filter)

        if not tasks:
            print("No tasks found.")
            return

        # Print header
        if status_filter:
            print(f"\n{status_filter.value.capitalize()} Tasks:")
        else:
            print("\nAll Tasks:")

        print("-" * 60)

        # Print tasks
        for task in tasks:
            created = task.created_at[:10]  # Just date part
            print(f"{task} (created: {created})")

        # Print summary
        total = len(tasks)
        completed = sum(1 for t in tasks if t.is_completed())
        pending = total - completed

        print("-" * 60)
        print(f"Total: {total} | Pending: {pending} | Completed: {completed}\n")

    def cmd_complete(self, args: argparse.Namespace) -> None:
        """Mark task as completed."""
        task = self.storage.complete_task(args.id)
        print(f"✓ Completed task #{task.id}: {task.title}")

    def cmd_delete(self, args: argparse.Namespace) -> None:
        """Delete task."""
        task = self.storage.get_task(args.id)  # Get before deleting for message
        self.storage.delete_task(args.id)
        print(f"✓ Deleted task #{task.id}: {task.title}")

    def cmd_show(self, args: argparse.Namespace) -> None:
        """Show task details."""
        task = self.storage.get_task(args.id)

        print(f"\nTask #{task.id}")
        print("=" * 60)
        print(f"Title:      {task.title}")
        print(f"Priority:   {task.priority.value}")
        print(f"Status:     {task.status.value}")
        print(f"Created:    {task.created_at}")

        if task.completed_at:
            print(f"Completed:  {task.completed_at}")

        print("=" * 60 + "\n")


def main() -> int:
    """Main entry point for CLI."""
    cli = TaskManagerCLI()
    return cli.run()


if __name__ == "__main__":
    sys.exit(main())
