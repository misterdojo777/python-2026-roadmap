"""Building Programs - Module 05: CLI Tools
=========================================

Master command-line interface development:
- argparse for CLI argument parsing
- Subcommands pattern
- Input validation
- Help messages and documentation
- Script organization
- Environment variables

Prerequisites: Foundation Layer + Modules 01-04
Time: 1.5-2 hours
"""

import os
import argparse
from pathlib import Path

###1: BASIC ARGPARSE

print("BASIC ARGPARSE")
print("""
argparse is Python's standard library for parsing command-line arguments.

Basic pattern:
    parser = argparse.ArgumentParser(description="...")
    parser.add_argument("name", help="...")
    args = parser.parse_args()

Try running this script with different arguments:
    python examples.py --help
    python examples.py --name Alice
    python examples.py --name Bob --age 30
""")


def basic_cli_example() -> None:
    """Demonstrate basic CLI parsing."""
    parser = argparse.ArgumentParser(
        description="Basic CLI example",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--name",
        type=str,
        default="World",
        help="Name to greet",
    )

    parser.add_argument(
        "--age",
        type=int,
        help="Age (optional)",
    )

    # For demonstration, parse empty args
    args = parser.parse_args([])

    print("\nParsed arguments:")
    print(f"  name: {args.name}")
    print(f"  age: {args.age}")


basic_cli_example()


###2: POSITIONAL AND OPTIONAL ARGUMENTS

print("POSITIONAL VS OPTIONAL ARGUMENTS")
print("""
Positional arguments:
    - Required by default
    - Specified by position
    - No -- or - prefix

Optional arguments:
    - Start with -- or -
    - Can have default values
    - Can be flags (store_true/store_false)

Example:
    python script.py input.txt --output result.txt --verbose
""")


def file_processor_cli() -> None:
    """CLI for file processing."""
    parser = argparse.ArgumentParser(description="Process a file")

    # Positional argument (required)
    parser.add_argument(
        "input_file",
        type=str,
        help="Input file path",
    )

    # Optional arguments
    parser.add_argument(
        "-o", "--output",
        type=str,
        default="output.txt",
        help="Output file path (default: output.txt)",
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output",
    )

    # Demo with sample args
    args = parser.parse_args(["data.txt", "--output", "result.txt", "--verbose"])

    print("\nFile processor configuration:")
    print(f"  Input: {args.input_file}")
    print(f"  Output: {args.output}")
    print(f"  Verbose: {args.verbose}")


file_processor_cli()


###3: SUBCOMMANDS

print("SUBCOMMANDS PATTERN")
print("""
Subcommands allow multiple operations in one CLI tool.
Example: git clone, git commit, git push

Pattern:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    create_parser = subparsers.add_parser("create")
    delete_parser = subparsers.add_parser("delete")
""")


def task_cli() -> None:
    """CLI with subcommands for task management."""
    parser = argparse.ArgumentParser(
        description="Task Manager CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # 'add' subcommand
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", type=str, help="Task title")
    add_parser.add_argument(
        "--priority",
        type=str,
        choices=["low", "medium", "high"],
        default="medium",
        help="Task priority",
    )

    # 'list' subcommand
    list_parser = subparsers.add_parser("list", help="List all tasks")
    list_parser.add_argument(
        "--status",
        type=str,
        choices=["pending", "done"],
        help="Filter by status",
    )

    # 'complete' subcommand
    complete_parser = subparsers.add_parser("complete", help="Mark task as complete")
    complete_parser.add_argument("task_id", type=int, help="Task ID")

    # Demo: add command
    args = parser.parse_args(["add", "Write docs", "--priority", "high"])

    print(f"\nCommand: {args.command}")
    if args.command == "add":
        print(f"  Title: {args.title}")
        print(f"  Priority: {args.priority}")


task_cli()


###4: VALIDATION AND ERROR HANDLING

print("VALIDATION AND ERROR HANDLING")
print("""
Always validate CLI inputs:
    - Check file existence
    - Validate ranges
    - Handle invalid inputs gracefully
    - Provide helpful error messages
""")


def validate_file(file_path: str) -> Path:
    """Validate that file exists."""
    path = Path(file_path)
    if not path.exists():
        raise argparse.ArgumentTypeError(f"File not found: {file_path}")
    if not path.is_file():
        raise argparse.ArgumentTypeError(f"Not a file: {file_path}")
    return path


def validate_positive_int(value: str) -> int:
    """Validate positive integer."""
    try:
        ivalue = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid integer: {value}")

    if ivalue <= 0:
        raise argparse.ArgumentTypeError(f"Must be positive: {value}")

    return ivalue


def validated_cli() -> None:
    """CLI with custom validation."""
    parser = argparse.ArgumentParser(description="CLI with validation")

    parser.add_argument(
        "--count",
        type=validate_positive_int,
        default=1,
        help="Positive integer count",
    )

    # Demo with valid input
    args = parser.parse_args(["--count", "5"])
    print(f"\nValidated count: {args.count}")


validated_cli()


###5: PRACTICAL EXAMPLE - FILE ANALYZER CLI

print("PRACTICAL EXAMPLE - File Analyzer CLI")

class FileAnalyzer:
    """Analyze text files."""

    def __init__(self, file_path: Path) -> None:
        """Initialize analyzer."""
        self.file_path = file_path

    def analyze(self) -> dict[str, int]:
        """Analyze file and return statistics."""
        with self.file_path.open("r", encoding="utf-8") as f:
            content = f.read()
            lines = content.splitlines()

        return {
            "lines": len(lines),
            "words": len(content.split()),
            "chars": len(content),
            "non_empty_lines": sum(1 for line in lines if line.strip()),
        }


def file_analyzer_cli() -> None:
    """Complete file analyzer CLI."""
    parser = argparse.ArgumentParser(
        description="Analyze text files",
        epilog="Example: python examples.py analyze sample.txt --format json",
    )

    parser.add_argument(
        "file",
        type=str,
        help="File to analyze",
    )

    parser.add_argument(
        "--format",
        type=str,
        choices=["text", "json"],
        default="text",
        help="Output format",
    )

    parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Suppress non-essential output",
    )

    # Demo with this script file
    script_path = Path(__file__)
    args = parser.parse_args([str(script_path), "--format", "text"])

    print(f"\nAnalyzing: {args.file}")

    # Create temporary file for demo
    demo_file = Path("demo_analysis.txt")
    demo_file.write_text("Line 1\nLine 2\nLine 3\n\nLine 5")

    try:
        analyzer = FileAnalyzer(demo_file)
        stats = analyzer.analyze()

        if args.format == "text":
            print("\nFile Statistics:")
            for key, value in stats.items():
                print(f"  {key}: {value}")
        else:
            import json
            print(json.dumps(stats, indent=2))

    finally:
        demo_file.unlink()


file_analyzer_cli()


###6: ENVIRONMENT VARIABLES

print("ENVIRONMENT VARIABLES")
print("""
Environment variables for configuration:
    import os

    api_key = os.getenv("API_KEY", "default_key")
    debug = os.getenv("DEBUG", "false").lower() == "true"

Priority order (highest to lowest):
    1. Command-line arguments
    2. Environment variables
    3. Config files
    4. Default values
""")

def env_aware_cli() -> None:
    """CLI that respects environment variables."""
    parser = argparse.ArgumentParser(description="Environment-aware CLI")

    # Check environment variable first, then CLI arg
    default_output = os.getenv("OUTPUT_DIR", "./output")

    parser.add_argument(
        "--output-dir",
        type=str,
        default=default_output,
        help=f"Output directory (default: {default_output})",
    )

    parser.add_argument(
        "--api-key",
        type=str,
        default=os.getenv("API_KEY"),
        help="API key (or set API_KEY env var)",
    )

    args = parser.parse_args([])

    print("\nConfiguration:")
    print(f"  Output dir: {args.output_dir}")
    print(f"  API key: {'***' if args.api_key else 'Not set'}")


env_aware_cli()


###7: BEST PRACTICES

print("CLI BEST PRACTICES")
print("""
1. Provide helpful error messages:
   ✓ "File not found: data.txt"
   ✗ "Error occurred"

2. Use --help effectively:
   - Clear descriptions
   - Example usage in epilog
   - Document default values

3. Exit codes:
   - 0 = success
   - 1 = general error
   - 2 = invalid usage

4. Support standard conventions:
   - Use -v/--verbose for verbosity
   - Use -o/--output for output files
   - Use -h/--help for help (automatic)

5. Configuration hierarchy:
   1. CLI args (highest priority)
   2. Environment variables
   3. Config files
   4. Defaults (lowest priority)

6. Validation:
   - Validate early
   - Fail fast with clear messages
   - Use custom type validators

7. Organization:
   - One command = one function
   - Separate parsing from logic
   - Use classes for complex tools
""")


# EXERCISES

print("EXERCISES - TRY IT YOURSELF!")
print("""
1. Create a calculator CLI with subcommands (add, subtract, multiply, divide)
2. Build a file search CLI that finds files by extension
3. Create a TODO CLI with add/list/complete/delete commands
4. Build a log analyzer with filtering options
5. Create a batch file renamer with preview mode

Challenge: Build a CLI that:
- Reads a CSV file
- Filters rows based on criteria
- Exports to JSON or CSV
- Has --verbose flag for debugging
""")


# SUMMARY

print("MODULE SUMMARY")
print("""
✅ What you learned:
   1. argparse for CLI argument parsing
   2. Positional vs optional arguments
   3. Subcommands pattern
   4. Custom validation
   5. Environment variables
   6. Error handling and exit codes
   7. CLI best practices
📚 Next: 06_mini_project/ - Put it all together!

💡 Pro tips:
   - Write clear help messages
   - Validate inputs early
   - Follow UNIX conventions
   - Support --verbose for debugging
   - Test with edge cases
""")


def main() -> None:
    """Main function."""
    print("\n🐍 Building Programs 05: CLI Tools")
    print("\nRun this script with --help to see CLI examples!")

if __name__ == "__main__":
    main()
