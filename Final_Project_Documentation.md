# Sales Performance Dashboard — Project Documentation (Audit Draft)

**Project:** Sales Performance Dashboard using Python, Oracle SQL and Power BI  
**Student level:** Second year | **Audit date:** 15 December 2026  
**Status:** Documentation draft. The project is not yet fully verified; see Final Audit and Submission Checklist.

## 1. Abstract

This project develops a student-scale retail sales analysis workflow using Python and Pandas, Oracle SQL, and Power BI. It uses invoice-line transactions from the public Online Retail dataset. Python prepares the data and records quality findings, Oracle stores the cleaned records in a fact-and-dimension schema and provides analytical views, and Power BI presents sales indicators and interactive charts. The project report records a cleaned dataset of 536,641 rows and net sales of GBP 9,748,131.07. A Power BI DAX comparison was observed to return the same row count and sales total for the CSV and Oracle detail view. Other comparisons and dashboard interaction tests remain outstanding, so this does not establish that every acceptance criterion has passed.

## 2. Introduction

Retail transaction data is recorded at product-line grain: one invoice can contain multiple products and appear in multiple rows. Summarizing it without consistent rules can overcount orders or treat returns and cancellations as sales. This project prepares invoice lines, calculates sales measures, stores data in Oracle, and explores product, time, and country performance in Power BI.

## 3. Problem statement

A retailer needs a clear way to review sales movement over time, identify products and countries contributing to sales, and understand the effect of returns and cancellations. Raw invoice lines are difficult to interpret directly. This project addresses that need by profiling the source, documenting data quality, calculating line sales consistently, storing the prepared data in Oracle, and presenting results in an interactive dashboard. The dataset has no cost, profit, category, or region field, so this project does not claim to measure profit, category performance, or regional performance; Country is used for geographic analysis.

## 4. Objectives

- Inspect and clean transaction-line data while preserving valid returns and missing customer identifiers.
- Derive line sales as quantity multiplied by unit price.
- Summarize net sales, invoice counts, products, monthly movement, and country performance.
- Load cleaned records into Oracle tables related through a simple star schema.
- Present selected measures and trends in Power BI.
- Reconcile comparable row counts and sales totals between tools.

## 5. Tools and technologies

Python and Pandas; Jupyter Notebook and Python script; Oracle Database and SQL Developer; Power BI Desktop; CSV for data exchange. The project requirements file is present; confirm its package list on the machine used for the final notebook rerun.

## 6. Dataset description

The project identifies its source as Kaggle E-Commerce Data by Carrie, based on UCI Online Retail. UCI describes transaction records from a UK online retailer between December 2010 and December 2011 and records 541,909 instances.

| Source column | Meaning |
|---|---|
| InvoiceNo | Invoice identifier; values beginning with C indicate cancellations. |
| StockCode | Product/item code. |
| Description | Product/item description. |
| Quantity | Units on the invoice line; negative values can represent returns/corrections. |
| InvoiceDate | Invoice date and time. |
| UnitPrice | Price per unit, denominated in sterling. |
| CustomerID | Customer identifier; blank values are retained as unknown. |
| Country | Country associated with the customer. |

The data grain is one product line on an invoice, not one row per order. The source has no category, region, cost, profit, inventory, or discount field. The project derives SalesAmount as Quantity × UnitPrice; this is a sales value, not profit or audited accounting revenue.

## 7. Methodology

1. Preserve data/raw/data.csv unchanged.
2. Read identifiers as text and inspect shape, first/last records, data types, missing values, and exact duplicates.
3. Remove exact duplicate rows according to the script; retain missing descriptions/customer IDs and negative quantity lines.
4. Parse dates and create cancellation, quality, and year/month fields.
5. Calculate line sales; flag negative unit-price rows as invalid and exclude their sales amount.
6. Export a cleaned CSV, quality report, and monthly/product/country charts.
7. Load the CSV into Oracle staging, populate dimensions and the fact table, create analytical queries/views, and reconcile.
8. Import the CSV and Oracle view into Power BI, create measures and visuals, test filters/drill-down, and save the PBIX.

The inspected notebook contains five cells but no saved execution counts or cell outputs. It calls the Python script to produce outputs. Rerun the notebook/script before claiming a reproducible execution record.

## 8. Python implementation

The inspected script uses Pandas to read the raw CSV, check expected source columns, record shape/missing values/duplicates, remove exact duplicates, trim strings, parse numeric/date fields, add quality and calendar fields, calculate line sales, write the cleaned CSV, generate the quality report, and create three SVG charts.

The checked-in Step 2 report records the following values. This audit inspected the report and script but did not rerun Python to independently recalculate them:

- Raw data: 541,909 rows × 8 columns.
- Exact duplicate rows removed: 5,268.
- Cleaned data: 536,641 rows × 16 columns.
- Missing values retained: 1,454 descriptions and 135,037 customer IDs.
- Negative quantity rows retained: 10,587; cancellation rows retained: 9,251; negative unit-price rows flagged: 2.
- Valid sales lines recorded: 536,639.
- Recorded positive sales: GBP 10,642,110.80; return value: GBP 893,979.73; net sales: GBP 9,748,131.07.
- Recorded regular non-cancellation positive-quantity invoices: 20,726.
- Recorded net sales per regular invoice: GBP 470.33.

Reconfirm these values by rerunning the script and reviewing its regenerated report. Keep cancellation and negative quantity records according to the documented rule; do not delete them silently.

## 9. Oracle SQL implementation

The inspected SQL files define a text staging table, dimensions for date/product/customer/country, and a transaction-line fact table with surrogate key and foreign keys. A product category mapping table is present but empty. The SQL files include load statements, KPI and analytical queries, product ranking with a window function, Power BI views, and validation statements.

The separate SQL validation report still says PENDING ORACLE EXECUTION, with actual Oracle outputs pending. A later Power BI DAX comparison showed 536,641 rows and GBP 9,748,131.07 in both the cleaned CSV and Oracle detail view. This supports a row-count and total comparison in the loaded Power BI model, but does not prove every SQL validation query, dimension load, orphan check, monthly result, or ranking query passed.

## 10. Power BI dashboard explanation

The PBIX file exists at power_bi/Sales_Performance_Dashboard.pbix. Prior inspection of the open report showed cards for Total Sales, Total Transactions, Average Sales, and Total Products; a date hierarchy visual; a sales-by-country bar chart; a top-products chart; and date, country, and stock-code selectors.

The earlier card values displayed Sales 9.75M, Transactions 26K, Average Sales 376.38, and Products 4K. The transaction card used distinct invoice numbers across the full CSV; it is not the same KPI as regular positive non-cancellation orders (20,726 in the Step 2 report). Average Sales divided total sales by that broader invoice count (displayed as 376.38), while the report's net sales per regular invoice is GBP 470.33. Choose one definition and use it consistently in Python, SQL, DAX, labels, and documentation.

A DAX measure text file exists with proposed Oracle-view measures; its presence does not prove those measures are installed in the PBIX. Category chart/slicer requirements cannot be met from the source as currently scoped. Country replaces Region because there is no Region field.

## 11. Results and findings

The quality report records that exact duplicate lines were removed; missing customer IDs/descriptions were retained; negative quantities were retained as returns/corrections; two negative-price rows were flagged and excluded from sales; zero-price rows were retained; and Country is the available geographic field.

The report contains top-ten products, monthly totals, and country totals, but this audit did not independently recompute them or compare them against actual Oracle query outputs. Do not call them cross-tool verified until corresponding SQL outputs are saved and compared.

The Power BI DAX check observed during the project returned CSV rows 536,641; Oracle detail rows 536,641; CSV sales GBP 9,748,131.07; and Oracle sales GBP 9,748,131.07. This verifies those two values for that query only. Monthly, top-ten product, country, KPI-definition, slicer-interaction, and drill-down checks remain pending.

## 12. Conclusion

Core data and implementation artifacts are present, and a row-count/net-sales comparison between the cleaned CSV and Oracle detail view was observed to match through Power BI. The notebook has no saved execution record, Oracle's own validation report remains pending, transaction KPI definitions differ, and detailed visual/interaction checks are not verified. The work is a substantial project draft but is not fully audited for final acceptance.

## 13. Future scope

- Add a cited, authentic product-category mapping if category analysis is required.
- Define a consistent order-count and average-sales measure, then reconcile it across tools.
- Add customer analysis only with an explicit missing-ID policy.
- Add profit/margin only if reliable cost data is obtained.
- Test dashboard filters, visuals, and drill-down against named SQL results.
- Version the project in Git after checking licensing and excluding credentials/non-redistributable data where required.

## 14. References

1. Chen, D. (2015). Online Retail [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33
2. Carrie. E-Commerce Data. Kaggle. https://www.kaggle.com/datasets/carrie1/ecommerce-data. Verify current Kaggle metadata/license before redistribution.
3. Oracle SQL Developer, Concepts and Usage. https://docs.oracle.com/en/database/oracle/sql-developer/24.3/rptug/sql-developer-concepts-usage.html
4. Microsoft Learn, Connect to an Oracle database with Power BI Desktop. https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-connect-oracle-database
5. Project source files: src/clean_and_analyze.py; sql/step3/; power_bi/sales_dashboard_measures.dax; reports/data_quality_report.md.

