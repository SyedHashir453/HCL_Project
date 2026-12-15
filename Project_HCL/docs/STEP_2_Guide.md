# Step 2 guide: Python cleaning and exploratory analysis

## What the script does

1. Reads the original CSV with Pandas and keeps invoice, stock, and customer identifiers as text initially. This protects values such as cancellation invoice numbers beginning with C and alphanumeric stock codes.
2. Profiles the source shape, column names, missing values, data types, and exact duplicate rows. The notebook shows the first and last 10 rows.
3. Removes only fully identical duplicate records. It does not remove missing customer IDs, blank descriptions, returns, cancellations, or other non-identical lines.
4. Trims text fields, converts Quantity and CustomerID to nullable whole-number types, converts UnitPrice to numeric, and parses dates using the source's month/day/year format.
5. Adds flags for cancellations, negative quantities, negative prices, and sales-line validity. SalesAmount is Quantity multiplied by UnitPrice. Return rows remain negative and reduce net sales. The two negative-price rows are retained and flagged but excluded from revenue totals because they do not represent a usable selling price.
6. Adds YearMonth, InvoiceYear, and InvoiceMonth so the data can be grouped by month.
7. Calculates positive sales, return value, net sales, invoice counts, average sales per regular invoice, average line sales, top products, monthly totals, and country totals.
8. Exports UTF-8 CSV with ISO-style timestamps and blank fields for missing values. InvoiceNo and StockCode stay text; this is useful for Oracle imports.

## Run it

From PowerShell in the project folder, install requirements if necessary:

```powershell
python -m pip install -r requirements.txt
```

Run the script:

```powershell
python src/clean_and_analyze.py
```

Or open `notebooks/step2_data_cleaning_eda.ipynb` in Jupyter and run all cells. The supplied desktop Python bundled with Codex may be used for this project if the regular `python` command is not installed; select a Python 3 kernel that has Pandas installed.

## Actual source fields

`InvoiceNo` (invoice identifier), `StockCode` (product identifier), `Description` (product text), `Quantity` (units on the line), `InvoiceDate` (invoice timestamp), `UnitPrice` (price per unit), `CustomerID` (nullable customer identifier), and `Country` (market/country). There is no `Sales` or `Region` column. Source-currency sales are derived as Quantity x UnitPrice; country is used for geographic analysis.

## Important interpretation

The data includes 5,268 exact repeated rows. The pipeline removes these exact duplicates once and documents the count. Returns and cancellations are valid business events: do not discard them. Net sales include negative quantity lines. Average net sales per regular invoice uses net sales as numerator and the distinct non-cancellation positive-quantity invoice count as denominator; because returns are still subtracted from the numerator, interpret this consistently. The report contains the actual execution results.

The pipeline writes the cleaned dataset to `data/processed/online_retail_cleaned.csv`, a data quality and EDA report to `reports/data_quality_report.md`, and three charts (top products, monthly sales, country sales) as SVG files in `reports/eda_charts/`.


## Proof screenshots to capture

Keep the three Step 1 screenshots separate from these Step 2 screenshots. The Step 1 images are stored directly in `reports/`; the Step 2 evidence is in `reports/screenshots/`.

1. **Notebook run:** show the executed notebook with the shape, duplicate/missing checks, and the final successful output visible.
2. **Cleaned CSV:** open `data/processed/online_retail_cleaned.csv` in Excel and show the header plus several records, including the ISO timestamp and derived `SalesAmount` column.
3. **Quality report:** show `reports/data_quality_report.md` with the measured KPI totals and quality findings.
4. **EDA charts:** capture the monthly sales chart and one of the product/country charts open in a browser.
5. **Project folders:** show the project root with `data`, `docs`, `notebooks`, `reports`, and `src`; optionally show `data/processed` and `reports/eda_charts` contents.
6. **Original preserved:** show `data/raw/data.csv` still present separately from the cleaned export.

Capture actual application windows after running the notebook/script; do not use a screenshot of code alone as proof that the output was generated.
