# Sales Performance Dashboard

Second-year academic project: **Sales Performance Dashboard using Python, Oracle SQL and Power BI**.

This repository contains the project code, Oracle scripts, Power BI report, EDA figures, and a fact-based project report. The report records completed work and clearly identifies checks still pending; it does not claim full acceptance verification.

## Dataset

The project uses the Kaggle **E-Commerce Data** copy of the UCI Online Retail dataset. To avoid publicly redistributing a dataset copy whose exact Kaggle license has not been confirmed, the CSV files are not committed here.

1. Download `data.csv` from [Kaggle - E-Commerce Data](https://www.kaggle.com/datasets/carrie1/ecommerce-data).
2. Create `data/raw/` at the repository root and place the downloaded file there as `data.csv`.
3. The source CSV should have these columns: `InvoiceNo`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `UnitPrice`, `CustomerID`, `Country`.

The dataset has Country but no Region or Category field. It does not provide cost/profit fields. `SalesAmount` is derived as Quantity x UnitPrice and is not profit.

## Repository contents

- `source/python/clean_and_analyze.py` - Python cleaning and EDA workflow.
- `source/notebooks/step2_data_cleaning_eda.ipynb` - notebook wrapper for the workflow.
- `source/sql/step3/` - Oracle schema, load, analytical query, view, and validation scripts.
- `source/power_bi/` - PBIX and DAX measures.
- `reports/` - data quality report, generated EDA figures, SQL validation status, and final PDF report.
- `docs/` - project definition, documentation draft, and audit checklist.

Local CSV datasets and screenshots containing device-specific paths are intentionally excluded from this public repository. Step 2 report panels are generated charts, not screenshots of Jupyter or Power BI.

## Run Python

Use Python with the packages listed in `source/python/requirements.txt`. From the repository root:

```powershell
python source/python/clean_and_analyze.py
```

The script reads `data/raw/data.csv`, then writes `data/processed/online_retail_cleaned.csv`, `reports/data_quality_report.md`, and SVG figures under `reports/eda_charts/`.

Open the notebook from the repository root so its working directory is the root, then run its cells. The notebook delegates the detailed work to the same Python script.

## Oracle and Power BI status

Run the Oracle scripts in order in SQL Developer. The saved SQL validation report currently says the live SQL validation is pending. A prior Power BI DAX comparison was observed to show matching CSV/Oracle-view detail row counts (536,641) and sales sums (GBP 9,748,131.07), but that is not a complete validation of Oracle constraints, analytic totals, or dashboard behavior.

The recorded Power BI cards use transaction/average definitions that differ from the Python regular-order definitions. Reconcile those measures and test slicer interactions and drill-down before describing the dashboard as fully verified. See `reports/Sales_Performance_Dashboard_Project_Report.pdf` and `Verification_Report.md` for detail.

## References

- [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail)
- [Kaggle E-Commerce Data](https://www.kaggle.com/datasets/carrie1/ecommerce-data)
- [Oracle SQL Developer documentation](https://docs.oracle.com/en/database/oracle/sql-developer/24.3/rptug/sql-developer-concepts-usage.html)
- [Power BI Oracle database connector](https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-connect-oracle-database)

Never commit database passwords, tokens, credential exports, or local connection files.
