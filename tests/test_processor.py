"""
Tests for bulk-excel-processor.
Run with:  pytest tests/ -v
"""

import os
import pytest
import pandas as pd
from pathlib import Path

from src.cleaner import (
    clean_column_names,
    drop_empty,
    strip_whitespace,
    fix_data_types,
    remove_duplicates,
)
from src.merger import merge_dataframes
from src.processor import find_excel_files


# ── cleaner tests ─────────────────────────────────────────────────────────────

class TestCleanColumnNames:
    def test_spaces_become_underscores(self):
        df = pd.DataFrame(columns=["First Name", "Last Name"])
        result = clean_column_names(df)
        assert list(result.columns) == ["first_name", "last_name"]

    def test_special_chars_stripped(self):
        df = pd.DataFrame(columns=["Col#1!", "$ Amount"])
        result = clean_column_names(df)
        assert list(result.columns) == ["col_1", "amount"]

    def test_duplicate_columns_suffixed(self):
        df = pd.DataFrame([[1, 2, 3]], columns=["id", "id", "id"])
        result = clean_column_names(df)
        assert result.columns[0] == "id"
        assert result.columns[1] == "id_1"
        assert result.columns[2] == "id_2"


class TestDropEmpty:
    def test_removes_all_nan_rows(self):
        df = pd.DataFrame({"a": [1, None, 3], "b": [4, None, 6]})
        result = drop_empty(df)
        assert len(result) == 2

    def test_removes_all_nan_cols(self):
        df = pd.DataFrame({"a": [1, 2], "b": [None, None]})
        result = drop_empty(df)
        assert "b" not in result.columns


class TestStripWhitespace:
    def test_strips_string_cells(self):
        df = pd.DataFrame({"name": ["  Alice  ", " Bob"], "age": [30, 25]})
        result = strip_whitespace(df)
        assert result["name"].tolist() == ["Alice", "Bob"]


class TestRemoveDuplicates:
    def test_exact_duplicates_removed(self):
        df = pd.DataFrame({"a": [1, 1, 2], "b": ["x", "x", "y"]})
        result = remove_duplicates(df)
        assert len(result) == 2


# ── merger tests ──────────────────────────────────────────────────────────────

class TestMergeDataframes:
    def test_empty_list(self):
        result = merge_dataframes([])
        assert result.empty

    def test_single_frame_returned_as_is(self):
        df = pd.DataFrame({"a": [1, 2]})
        result = merge_dataframes([df])
        assert result.equals(df)

    def test_aligns_different_columns(self):
        df1 = pd.DataFrame({"a": [1], "b": [2]})
        df2 = pd.DataFrame({"a": [3], "c": [4]})
        result = merge_dataframes([df1, df2])
        assert set(result.columns) == {"a", "b", "c"}
        assert len(result) == 2

    def test_meta_columns_last(self):
        df1 = pd.DataFrame({"_source_file": ["f1"], "value": [1]})
        df2 = pd.DataFrame({"_source_file": ["f2"], "value": [2]})
        result = merge_dataframes([df1, df2])
        assert result.columns[-1] == "_source_file"


# ── processor tests ───────────────────────────────────────────────────────────

class TestFindExcelFiles:
    def test_returns_empty_for_nonexistent_folder(self):
        result = find_excel_files("/nonexistent/path/xyz")
        assert result == []

    def test_finds_xlsx_files(self, tmp_path):
        (tmp_path / "a.xlsx").touch()
        (tmp_path / "b.txt").touch()
        result = find_excel_files(str(tmp_path))
        assert len(result) == 1
        assert result[0].endswith("a.xlsx")
