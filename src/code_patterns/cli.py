"""CLI for code archeology report generation."""

import argparse
import sys
from pathlib import Path

from code_patterns.reporter import generate_report


def main() -> None:
    """Parse args and run report generation."""
    parser = argparse.ArgumentParser(
        description="Code archeology: pattern detection report"
    )
    sub = parser.add_subparsers(dest="command", required=True)
    report_parser = sub.add_parser(
        "report", help="Generate markdown report for a directory"
    )
    report_parser.add_argument("path", type=Path, help="Target directory to analyze")
    report_parser.add_argument(
        "--output",
        "-o",
        type=Path,
        help="Write report to file instead of stdout",
    )
    report_parser.add_argument(
        "--exclude-imports",
        action="store_true",
        help="Exclude import boilerplate clones from snippet report",
    )
    report_parser.add_argument(
        "--exclude-strings",
        action="store_true",
        help="Exclude string literal clones from snippet report",
    )
    report_parser.add_argument(
        "--no-exclude-module-level",
        action="store_true",
        help="Include clones at module level (outside functions/classes)",
    )
    args = parser.parse_args()

    if args.command == "report":
        path = args.path.resolve()
        if not path.is_dir():
            print(f"Error: {path} is not a directory", file=sys.stderr)
            sys.exit(1)
        exclude_module_level = not getattr(
            args, "no_exclude_module_level", False
        )
        report = generate_report(
            path,
            exclude_imports=args.exclude_imports,
            exclude_strings=args.exclude_strings,
            exclude_module_level=exclude_module_level,
        )
        if args.output:
            args.output.write_text(report, encoding="utf-8")
        else:
            print(report)


if __name__ == "__main__":
    main()
