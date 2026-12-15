# Sales Performance Dashboard

**Academic project:** Sales Performance Dashboard using Python, Oracle SQL and Power BI  
**Current stage:** Step 1 — project definition and dataset setup

## Project objective

Prepare a student-level sales analysis project that uses Python to inspect and prepare retail transactions, Oracle SQL to store and summarize them, and Power BI to present sales trends, products, customers and countries.

## Dataset

The raw file is `data/raw/data.csv`, downloaded from Kaggle's [E-Commerce Data](https://www.kaggle.com/datasets/carrie1/ecommerce-data), based on the UCI [Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail). It contains 541,909 transaction-line rows and eight source columns. See [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) for the download record and [`docs/STEP_1_Project_Definition.md`](docs/STEP_1_Project_Definition.md) for the data dictionary and project plan.

The data is historical and denominated in GBP. It does not include cost, profit, discounts, inventory, or region, so this project will not report those measures. Keep the raw CSV unchanged. The original UCI dataset is CC BY 4.0; check the license shown for the exact Kaggle version before redistributing that copy.

## Project folders

- `data/raw/` — untouched downloaded dataset
- `data/processed/` — later prepared data
- `notebooks/` and `src/` — later Python exploration and scripts
- `sql/ddl/` and `sql/queries/` — later Oracle definitions and queries
- `power_bi/` — later Power BI file
- `docs/` — Step 1 guide, source record and diagrams
- `reports/` — screenshots, data quality report and insights summary
- `presentation/` — later presentation/demo material

## Current status

Step 1 materials are in `docs/`. Implementation and dashboard work have not started. The screenshots documenting the downloaded file, Excel view, and folder structure are in `reports/`.


## Step 2 ? Python cleaning and EDA

- Guide: `docs/STEP_2_Guide.md`
- Executable analysis: `src/clean_and_analyze.py`
- Notebook: `notebooks/step2_data_cleaning_eda.ipynb`
- Clean CSV: `data/processed/online_retail_cleaned.csv`
- Findings and KPI results: `reports/data_quality_report.md`
- EDA charts: `reports/eda_charts/`

Run from this folder with `python src/clean_and_analyze.py` after installing `requirements.txt`. See the guide for the cleaning decisions, date format, and KPI meanings. Step 3 has not been started.

## Step 3 — Oracle SQL implementation

- Guide and SQL Developer instructions: docs/STEP_3_Oracle_Guide.md
- Schema: sql/step3/00_schema.sql
- Import-to-star-schema load: sql/step3/01_load_dimensions_fact.sql
- Analytical queries and Power BI views: sql/step3/02_queries_views.sql
- SQL checks: sql/step3/03_validation.sql
- Validation status: reports/step3_sql_validation_report.md

The Oracle checks remain pending until they are run on an Oracle database and the actual results match the Python comparison values. Do not start Step 4 before those checks pass.
