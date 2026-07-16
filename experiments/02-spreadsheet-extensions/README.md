# Experiment 02: Jupyter Spreadsheet Extensions

Compare two interactive table/spreadsheet solutions for Jupyter.

## Environments

| Venv | Packages | Description |
|---|---|---|
| `.venv-ex02-ipydatagrid` | `jupyter`, `notebook`, `ipydatagrid` (v1.4.0) | Full-featured editable data grid |
| `.venv-ex02-itables` | `jupyter`, `notebook`, `itables` (v2.8.1) | Interactive DataFrame viewer (sort/filter/search) |

## Quick Start

Launch both simultaneously on different ports:

```bash
# Terminal 1 — ipydatagrid (port 8892)
.venv-ex02-ipydatagrid/bin/jupyter lab --port=8892 experiments/02-spreadsheet-extensions/ipydatagrid_demo.ipynb

# Terminal 2 — itables (port 8893)
.venv-ex02-itables/bin/jupyter lab --port=8893 experiments/02-spreadsheet-extensions/itables_demo.ipynb
```

Then open:
- http://localhost:8892 — ipydatagrid demo
- http://localhost:8893 — itables demo

## Test Data

| File | Description |
|---|---|
| `data/cities.csv` | 8 cities with GDP, population, area (can be read with `pd.read_csv()`) |
| `data/cities.xlsx` | Same data in Excel format (can be read with `pd.read_excel()`) |

## Notebooks

| File | Description |
|---|---|
| `ipydatagrid_demo.ipynb` | Editable DataGrid, read-only mode, conditional formatting |
| `itables_demo.ipynb` | Interactive DataFrame display, custom options (sort/search/filter) |

## Key Differences

| Feature | ipydatagrid | itables |
|---|---|---|
| Cell editing | ✅ Yes | ❌ Read-only |
| Sorting | ✅ | ✅ |
| Filtering | ✅ | ✅ |
| Pagination | ✅ Built-in | ✅ Built-in |
| Conditional formatting | ✅ Vega expressions | ❌ |
| Selection model | ✅ Complex (cell/row/column) | ❌ |
| Dependencies | `ipywidgets`, `bqplot` | None (zero-dep since v2.6) |
| Best for | Spreadsheet-style editing | DataFrame display/exploration |
