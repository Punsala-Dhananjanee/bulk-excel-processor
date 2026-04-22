#!/usr/bin/env python3
"""
Bulk Excel Processor — CLI
Usage:
    python main.py --input sample_data --output output --merge --clean --report
"""

import argparse
import sys
from src.processor import process_files


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="bulk-excel-processor",
        description="Process, clean, and merge multiple Excel files.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --input ./data --output ./output
  python main.py --input ./data --output ./output --merge
  python main.py --input ./data --output ./output --no-clean --no-report
        """,
    )
    p.add_argument("--input",  "-i", default="sample_data", help="Folder containing Excel files (default: sample_data)")
    p.add_argument("--output", "-o", default="output",      help="Folder for processed output  (default: output)")
    p.add_argument("--merge",        action="store_true",   help="Merge all sheets into one file")
    p.add_argument("--no-clean",     action="store_true",   help="Skip automatic data cleaning")
    p.add_argument("--no-report",    action="store_true",   help="Skip generating the summary report")
    return p


def main() -> None:
    args = build_parser().parse_args()

    print("=" * 55)
    print("  📊 Bulk Excel Processor")
    print("=" * 55)
    print(f"  Input  : {args.input}")
    print(f"  Output : {args.output}")
    print(f"  Merge  : {args.merge}")
    print(f"  Clean  : {not args.no_clean}")
    print(f"  Report : {not args.no_report}")
    print("=" * 55)

    summary = process_files(
        input_folder=args.input,
        output_folder=args.output,
        merge=args.merge,
        clean=not args.no_clean,
        report=not args.no_report,
    )

    print("\n" + "=" * 55)
    print("  ✅ Done!")
    print(f"  Files processed : {summary.get('files_processed', 0)}")
    print(f"  Total rows      : {summary.get('total_rows', 0)}")
    if summary.get("errors"):
        print(f"  ⚠ Errors        : {summary['errors']}")
    print("=" * 55)

    sys.exit(1 if summary.get("errors") else 0)


if __name__ == "__main__":
    main()
