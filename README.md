# 📊 Bulk Excel Processor

A Python CLI tool to **process, clean, and merge** multiple Excel files automatically.

---

## ✨ Features

| Feature | Details |
|---|---|
| 📂 Bulk processing | Handles `.xlsx`, `.xls`, `.xlsm` recursively |
| 🧹 Auto-cleaning | Removes empty rows/cols, fixes column names, strips whitespace, coerces types, drops duplicates |
| 🔗 Merge | Combines all sheets into one unified file |
| 📊 Report | Generates a formatted Excel summary report |
| 🖥️ CLI | Simple command-line interface with flags |

---

## 🗂️ Project Structure

```
bulk-excel-processor/
├── main.py                 # CLI entry point
├── generate_samples.py     # Creates demo Excel files
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── processor.py        # Core orchestration
│   ├── cleaner.py          # Data cleaning routines
│   ├── merger.py           # DataFrame merging
│   └── reporter.py         # Excel report generation
├── tests/
│   ├── __init__.py
│   └── test_processor.py   # pytest test suite
└── sample_data/            # Place your .xlsx files here
```

---

## 🚀 Quick Start

### 1. Clone and install

```bash
git clone https://github.com/YOUR_USERNAME/bulk-excel-processor.git
cd bulk-excel-processor
pip install -r requirements.txt
```

### 2. Generate sample data (optional)

```bash
python generate_samples.py
```

### 3. Run the processor

```bash
# Basic — clean each file and generate report
python main.py --input sample_data --output output

# Merge all sheets into one file
python main.py --input sample_data --output output --merge

# Skip cleaning and report
python main.py --input sample_data --output output --no-clean --no-report
```

---

## 🧹 Cleaning Steps

Each DataFrame is automatically cleaned in this order:

1. **Drop empty** — removes all-NaN rows and columns
2. **Normalise column names** — converts to `snake_case`, removes special chars
3. **Strip whitespace** — trims leading/trailing spaces in string cells
4. **Fix data types** — coerces numeric and datetime columns from strings
5. **Remove duplicates** — drops exact duplicate rows

---

## 📤 Output Files

| File | Description |
|---|---|
| `*_processed.xlsx` | Cleaned version of each input file |
| `merged_output.xlsx` | All sheets merged (only with `--merge`) |
| `processing_report.xlsx` | Summary + column stats |

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

---

## 📋 CLI Options

| Flag | Default | Description |
|---|---|---|
| `--input` / `-i` | `sample_data` | Input folder |
| `--output` / `-o` | `output` | Output folder |
| `--merge` | off | Merge all sheets into one file |
| `--no-clean` | off | Disable auto-cleaning |
| `--no-report` | off | Disable report generation |

---

## 🤝 Contributing

Pull requests are welcome! Please open an issue first to discuss changes.

---

## 📄 License

MIT
