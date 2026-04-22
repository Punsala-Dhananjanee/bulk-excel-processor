"""
Generate sample Excel files for testing/demo.
Run: python generate_samples.py
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

OUT = "sample_data"
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(42)


def rand_dates(n: int):
    base = datetime(2024, 1, 1)
    return [base + timedelta(days=int(d)) for d in rng.integers(0, 365, n)]


# ── File 1: Sales data ────────────────────────────────────────────────────────
sales = pd.DataFrame({
    "Order ID":    [f"ORD-{i:04d}" for i in range(1, 51)],
    "Customer":    rng.choice(["Alice", "Bob", "Charlie", "Diana", "Eve"], 50),
    "Product":     rng.choice(["Widget A", "Widget B", "Gadget X"], 50),
    "Quantity":    rng.integers(1, 20, 50),
    "Unit Price":  rng.uniform(10, 200, 50).round(2),
    "Order Date":  rand_dates(50),
    "Region":      rng.choice(["North", "South", "East", "West"], 50),
    "":            [None] * 50,          # empty column (will be cleaned)
})
# Add a few duplicates for cleaning demo
sales = pd.concat([sales, sales.iloc[:3]], ignore_index=True)

with pd.ExcelWriter(f"{OUT}/sales_q1.xlsx", engine="openpyxl") as writer:
    sales.to_excel(writer, sheet_name="Sales", index=False)
    print(f"✅ {OUT}/sales_q1.xlsx")


# ── File 2: Inventory data ────────────────────────────────────────────────────
inventory = pd.DataFrame({
    "  SKU  ":      [f"SKU-{i:03d}" for i in range(1, 31)],
    "Product Name": rng.choice(["Widget A", "Widget B", "Gadget X", "Gadget Y"], 30),
    "Stock":        rng.integers(0, 500, 30),
    "Reorder Pt":   rng.integers(10, 100, 30),
    "Cost ($)":     rng.uniform(5, 150, 30).round(2),
    "Supplier":     rng.choice(["SupplierA", "SupplierB", "SupplierC"], 30),
    "Last Updated": rand_dates(30),
})

with pd.ExcelWriter(f"{OUT}/inventory.xlsx", engine="openpyxl") as writer:
    inventory.to_excel(writer, sheet_name="Stock", index=False)
    print(f"✅ {OUT}/inventory.xlsx")


# ── File 3: Multi-sheet HR data ───────────────────────────────────────────────
employees = pd.DataFrame({
    "Emp ID":       [f"E{i:03d}" for i in range(1, 21)],
    "Full Name":    [f"Employee {i}" for i in range(1, 21)],
    "Department":   rng.choice(["Engineering", "Sales", "HR", "Finance"], 20),
    "Salary":       rng.integers(40000, 120000, 20),
    "Start Date":   rand_dates(20),
    "  ":           [None] * 20,   # whitespace column name (will be cleaned)
})

attendance = pd.DataFrame({
    "Emp ID":     [f"E{i:03d}" for i in rng.choice(range(1, 21), 40)],
    "Date":       rand_dates(40),
    "Status":     rng.choice(["Present", "Absent", "WFH"], 40),
    "Hours":      rng.uniform(4, 9, 40).round(1),
})

with pd.ExcelWriter(f"{OUT}/hr_data.xlsx", engine="openpyxl") as writer:
    employees.to_excel(writer, sheet_name="Employees", index=False)
    attendance.to_excel(writer, sheet_name="Attendance", index=False)
    print(f"✅ {OUT}/hr_data.xlsx")

print("\nSample data ready in ./sample_data/")
