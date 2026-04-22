"""
Core Excel processing logic.
"""

import os
import glob
import pandas as pd
from pathlib import Path
from typing import Optional
from src.cleaner import clean_dataframe
from src.merger import merge_dataframes
from src.reporter import generate_report


def find_excel_files(folder: str) -> list[str]:
    """Find all .xlsx and .xls files in a folder."""
    patterns = ["*.xlsx", "*.xls", "*.xlsm"]
    files = []
    for pattern in patterns:
        files.extend(glob.glob(os.path.join(folder, "**", pattern), recursive=True))
    return sorted(files)


def load_excel_file(filepath: str) -> dict[str, pd.DataFrame]:
    """Load all sheets from an Excel file."""
    try:
        sheets = pd.read_excel(filepath, sheet_name=None)
        return {name: df for name, df in sheets.items()}
    except Exception as e:
        print(f"  ⚠ Could not read '{filepath}': {e}")
        return {}


def process_files(
    input_folder: str,
    output_folder: str,
    merge: bool = False,
    clean: bool = True,
    report: bool = True,
) -> dict:
    """
    Main entry point. Process all Excel files in input_folder.

    Returns a summary dict with counts and output paths.
    """
    os.makedirs(output_folder, exist_ok=True)

    excel_files = find_excel_files(input_folder)
    if not excel_files:
        print(f"No Excel files found in '{input_folder}'.")
        return {"files_found": 0}

    print(f"\n📂 Found {len(excel_files)} Excel file(s)")

    all_frames: list[pd.DataFrame] = []
    processed = 0
    errors = 0

    for filepath in excel_files:
        filename = Path(filepath).name
        print(f"\n🔄 Processing: {filename}")

        sheets = load_excel_file(filepath)
        if not sheets:
            errors += 1
            continue

        file_frames: list[pd.DataFrame] = []
        for sheet_name, df in sheets.items():
            print(f"   Sheet '{sheet_name}': {df.shape[0]} rows × {df.shape[1]} cols")
            if clean:
                df = clean_dataframe(df)
                print(f"   ✅ Cleaned → {df.shape[0]} rows × {df.shape[1]} cols")
            df["_source_file"] = filename
            df["_source_sheet"] = sheet_name
            file_frames.append(df)

        if not merge:
            # Save each file individually
            out_name = Path(filepath).stem + "_processed.xlsx"
            out_path = os.path.join(output_folder, out_name)
            combined = pd.concat(file_frames, ignore_index=True) if len(file_frames) > 1 else file_frames[0]
            combined.to_excel(out_path, index=False)
            print(f"   💾 Saved → {out_name}")

        all_frames.extend(file_frames)
        processed += 1

    summary = {
        "files_found": len(excel_files),
        "files_processed": processed,
        "errors": errors,
        "total_rows": sum(len(f) for f in all_frames),
    }

    if merge and all_frames:
        merged_df = merge_dataframes(all_frames)
        merged_path = os.path.join(output_folder, "merged_output.xlsx")
        merged_df.to_excel(merged_path, index=False)
        summary["merged_file"] = merged_path
        print(f"\n🔗 Merged {len(all_frames)} sheet(s) → merged_output.xlsx ({len(merged_df)} total rows)")

    if report:
        report_path = os.path.join(output_folder, "processing_report.xlsx")
        generate_report(all_frames, summary, report_path)
        summary["report_file"] = report_path
        print(f"\n📊 Report saved → processing_report.xlsx")

    return summary
