"""
Generate a formatted Excel processing report.
"""

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime


def generate_report(frames: list[pd.DataFrame], summary: dict, output_path: str) -> None:
    """Write a multi-sheet Excel report."""
    wb = Workbook()

    _write_summary_sheet(wb, summary, frames)
    _write_column_stats_sheet(wb, frames)

    # Remove default empty sheet
    if "Sheet" in wb.sheetnames:
        del wb["Sheet"]

    wb.save(output_path)


# ── helpers ──────────────────────────────────────────────────────────────────

_HEADER_FILL = PatternFill("solid", start_color="1F4E79")
_HEADER_FONT = Font(bold=True, color="FFFFFF", name="Arial", size=11)
_ALT_FILL    = PatternFill("solid", start_color="D6E4F0")
_BORDER      = Border(
    bottom=Side(style="thin", color="BFBFBF"),
    right=Side(style="thin", color="BFBFBF"),
)


def _style_header_row(ws, row: int, num_cols: int) -> None:
    for c in range(1, num_cols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = _HEADER_FILL
        cell.font = _HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center")


def _auto_width(ws) -> None:
    for col_cells in ws.columns:
        length = max((len(str(c.value or "")) for c in col_cells), default=10)
        ws.column_dimensions[get_column_letter(col_cells[0].column)].width = min(length + 4, 50)


def _write_summary_sheet(wb: Workbook, summary: dict, frames: list[pd.DataFrame]) -> None:
    ws = wb.create_sheet("Summary")

    # Title
    ws["A1"] = "Bulk Excel Processor — Run Report"
    ws["A1"].font = Font(bold=True, size=14, color="1F4E79", name="Arial")
    ws["A2"] = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    ws["A2"].font = Font(italic=True, color="7F7F7F", name="Arial", size=10)

    headers = ["Metric", "Value"]
    rows = [
        ("Files Found",      summary.get("files_found", 0)),
        ("Files Processed",  summary.get("files_processed", 0)),
        ("Errors",           summary.get("errors", 0)),
        ("Total Rows",       summary.get("total_rows", 0)),
        ("Total Sheets",     len(frames)),
        ("Merged File",      summary.get("merged_file", "—")),
    ]

    ws.append([])
    ws.append(headers)
    _style_header_row(ws, ws.max_row, 2)

    for i, row in enumerate(rows):
        ws.append(list(row))
        if i % 2 == 0:
            for c in range(1, 3):
                ws.cell(row=ws.max_row, column=c).fill = _ALT_FILL

    _auto_width(ws)


def _write_column_stats_sheet(wb: Workbook, frames: list[pd.DataFrame]) -> None:
    if not frames:
        return

    ws = wb.create_sheet("Column Stats")

    headers = ["Source File", "Sheet", "Column", "Non-Null", "Null", "Unique", "Dtype"]
    ws.append(headers)
    _style_header_row(ws, 1, len(headers))

    row_idx = 2
    for df in frames:
        src_file  = df["_source_file"].iloc[0]  if "_source_file"  in df.columns else "?"
        src_sheet = df["_source_sheet"].iloc[0] if "_source_sheet" in df.columns else "?"
        data_cols = [c for c in df.columns if not c.startswith("_")]

        for col in data_cols:
            s = df[col]
            ws.append([
                src_file, src_sheet, col,
                int(s.notna().sum()),
                int(s.isna().sum()),
                int(s.nunique()),
                str(s.dtype),
            ])
            if row_idx % 2 == 0:
                for c in range(1, len(headers) + 1):
                    ws.cell(row=row_idx, column=c).fill = _ALT_FILL
            row_idx += 1

    _auto_width(ws)
