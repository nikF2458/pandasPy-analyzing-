
# pandasPy — Interactive Terminal Pandas Lessons

A 1–9 Pandas practice set designed to run in terminal environments (**Termux** on Android, Linux/macOS shells, and **Windows CMD / PowerShell**) using `Assetto_Corsa_Cars.csv`.

## Project Structure

```text
.
├── Assetto_Corsa_Cars.csv
├── Assetto Corsa - Car list.pdf
├── init.py
├── lessons.json
├── pandasPy.py
├── run.js
├── .gitignore
└── pandasPy/
    ├── 01_inspect.py
    ├── 02_clean_features.py
    ├── 03_filter_sort.py
    ├── 04_group_aggregate.py
    ├── 05_missing_strings.py
    ├── 06_transform_bin.py
    ├── 07_select_reshape.py
    ├── 08_combine_export.py
    └── 09_extras_cleanup.py
```
[cite: 6, 8]

## Requirements

* **Node.js** (`node`) to run `run.js`[cite: 3, 5]
* **Python 3** (`python` or `python3`) with **`pandas`** installed
* Keep the folder structure intact so relative paths to `Assetto_Corsa_Cars.csv`, `lessons.json`, `pandasPy.py`, and `pandasPy/*.py` resolve cleanly[cite: 6, 8].

## Quick Start

1. Open your terminal (Termux, CMD, PowerShell, or Bash) and `cd` into the project folder:

   ```bash
   cd /path/to/cars
   ```
   *(In Termux, if under Downloads: `cd ~/storage/downloads/csv/cars`[cite: 8])*

2. Run a lesson (`1` through `9`) using `node run.js`:

   ```bash
   node run.js 1
   ```
   *(Omitting the number defaults to lesson `1`: `node run.js`[cite: 3, 5].)*

### Other Ways to Run

* **Direct Python:**
  ```bash
  python pandasPy.py pandasPy/01_inspect.py
  ```
  *(On Windows, if `python` isn't found, try `py pandasPy.py pandasPy/01_inspect.py`.)*

## Lessons (1–9)

1. **`01_inspect.py`** — Data inspection (`.shape`, `.columns`, `.dtypes`, `.head()`, `.tail()`, `.info()`, `.describe()`)[cite: 8]
2. **`02_clean_features.py`** — Cleaning and feature engineering (parsing displacement and derived columns)[cite: 8]
3. **`03_filter_sort.py`** — Filtering rows with conditions and `.isin()`, plus `.sort_values()`[cite: 8]
4. **`04_group_aggregate.py`** — `.value_counts()`, `.groupby()`, `.agg()`, and `.reset_index()`[cite: 8]
5. **`05_missing_strings.py`** — Missing data handling (`.isna()`, `.fillna()`, `.dropna()`) and `.str` methods[cite: 8]
6. **`06_transform_bin.py`** — Value mapping, `.assign()`, binning (`.cut()`, `.qcut()`), and `pd.get_dummies()`[cite: 8]
7. **`07_select_reshape.py`** — Indexing/filtering (`.loc[]`, `.iloc[]`, `.query()`) and reshaping (`.pivot_table()`, `pd.crosstab()`, `.melt()`)[cite: 8]
8. **`08_combine_export.py`** — Combining DataFrames (`pd.concat()`, `.merge()`) and exporting (`.to_csv()`, `.to_json()`)[cite: 8]
9. **`09_extras_cleanup.py`** — Extra methods (`.sample()`, `.nlargest()` / `.nsmallest()`, duplicates, `.rename()` / `.drop()`, `.apply()`, `.join()`) and display options[cite: 8]

