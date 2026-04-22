"""
Merge multiple DataFrames into one.
"""

import pandas as pd


def merge_dataframes(frames: list[pd.DataFrame]) -> pd.DataFrame:
    """
    Concatenate frames, aligning on common columns.
    Columns not present in a frame are filled with NaN.
    """
    if not frames:
        return pd.DataFrame()
    if len(frames) == 1:
        return frames[0]

    all_cols: list[str] = []
    seen: set[str] = set()
    for df in frames:
        for col in df.columns:
            if col not in seen:
                all_cols.append(col)
                seen.add(col)

    aligned = [df.reindex(columns=all_cols) for df in frames]
    merged = pd.concat(aligned, ignore_index=True)

    # Move metadata columns to end
    meta = [c for c in merged.columns if c.startswith("_")]
    data = [c for c in merged.columns if not c.startswith("_")]
    return merged[data + meta]
