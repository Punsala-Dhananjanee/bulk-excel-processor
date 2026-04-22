"""
Automatic DataFrame cleaning routines.
"""

import re
import pandas as pd


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Apply all cleaning steps and return a cleaned copy."""
    df = df.copy()
    df = drop_empty(df)
    df = clean_column_names(df)
    df = strip_whitespace(df)
    df = fix_data_types(df)
    df = remove_duplicates(df)
    return df


def drop_empty(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows and columns that are entirely empty."""
    df = df.dropna(how="all")
    df = df.loc[:, df.notna().any()]
    return df.reset_index(drop=True)


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Normalise column names to snake_case."""
    new_cols = []
    seen: dict[str, int] = {}
    for col in df.columns:
        name = str(col).strip().lower()
        name = re.sub(r"[^a-z0-9]+", "_", name)
        name = name.strip("_") or "column"
        if name in seen:
            seen[name] += 1
            name = f"{name}_{seen[name]}"
        else:
            seen[name] = 0
        new_cols.append(name)
    df.columns = new_cols
    return df


def strip_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """Strip leading/trailing whitespace from all string cells."""
    for col in df.columns:
        dtype_str = str(df[col].dtype)
        if dtype_str in ("object", "str") or dtype_str.startswith("string"):
            df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
    return df


def fix_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """Attempt numeric and datetime coercion on object columns."""
    for col in df.select_dtypes(include="object").columns:
        # Try numeric first
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() > df[col].notna().sum() * 0.5:
            df[col] = converted
            continue
        # Try datetime
        try:
            converted_dt = pd.to_datetime(df[col], errors="coerce", infer_datetime_format=True)
            if converted_dt.notna().sum() > df[col].notna().sum() * 0.5:
                df[col] = converted_dt
        except Exception:
            pass
    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove exact duplicate rows."""
    before = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    removed = before - len(df)
    if removed:
        print(f"   🗑  Removed {removed} duplicate row(s)")
    return df
