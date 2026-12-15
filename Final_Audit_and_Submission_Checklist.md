# Final Project Audit and Submission Checklist

Project folder inspected: user-provided Desktop project folder  
Audit date: 15 December 2026  
Decision: PROVISIONAL / INCOMPLETE EVIDENCE. Do not label the project fully complete yet.

## Audit scope

Files inspected: raw and cleaned CSV presence; Python source and notebook structure; quality report; Oracle schema/load/query/validation scripts; SQL validation report; Power BI DAX text; PBIX presence; README; Step 4 guide; screenshot and chart assets. A prior Power BI DAX query was observed comparing CSV and Oracle view totals/row counts. This audit did not rerun the Python script, execute SQL validation in SQL Developer, inspect PBIX internals, or retest slicer/drill-down behavior.

## Part 1 — Technical verification

| Requirement | Finding | Status |
|---|---|---|
| Original vs cleaned row count | Step 2 report records 541,909 source rows, 5,268 exact duplicates removed, and 536,641 cleaned rows. Script inspected; not independently recounted during this audit. | Reported; rerun needed |
| Missing values | Report records 1,454 missing descriptions and 135,037 missing customer IDs retained. | Reported; rerun needed |
| Duplicate handling | Script removes exact duplicate rows with keep-first. | Code inspected; rerun needed |
| Types/date handling | Script reads IDs as text, parses quantity/price/customer/date, and writes ISO timestamps. | Code inspected |
| Invalid values | Script retains negative quantities, flags negative prices, and excludes invalid lines from SalesAmount. Report records 2 negative-price rows and 0 invalid dates. | Reported; rerun needed |
| Python vs Oracle | SQL validation report explicitly says Oracle execution pending. | Not verified through SQL |
| CSV vs Oracle view via Power BI | Prior DAX query returned 536,641 rows and GBP 9,748,131.07 for both. | Verified for these two values only |
| Monthly trend match | Python report has monthly totals; no saved SQL comparison found. | Not verified |
| Top 10 products match | Python report has top-ten values; no saved SQL comparison found. | Not verified |
| Country performance match | Python report has country values; no saved SQL comparison found. | Not verified |
| KPI consistency | Earlier dashboard uses distinct all-invoice count (~26K) and average sales 376.38; Python report defines regular positive non-cancellation invoices (20,726) and net per regular invoice GBP 470.33. | Inconsistent |
| Slicers | Date, Country, and StockCode selectors were visible previously. Their interactions were not tested for all visuals. | Present; behavior unverified |
| Drill-down | Date hierarchy was visible. A successful drill down/up was not confirmed. | Unverified |
| Category | No category field; product category map is empty. | Not met without a cited category source |
| Region | Dataset has Country, not Region. A Country chart is appropriate if labeled accurately. | Scope limitation |
| KPI card coverage | Previously observed dashboard showed four cards: sales, transactions, average sales, products. No top-performing-product card was confirmed. | Partial / verify PBIX |

### KPI definition to resolve

- All invoices: distinct InvoiceNo across the full file; includes cancellation invoice identifiers and is not equivalent to completed orders.
- Regular orders: distinct invoice numbers for non-cancellation, positive-quantity eligible sales lines; Step 2 report records 20,726.
- Net sales per regular order: net sales divided by regular orders; report records GBP 470.33.
- Earlier dashboard Average Sales of GBP 376.38 used the broader invoice count.

Choose one definition, label it clearly, and use the same formula in Python, SQL, DAX, visual title, and documentation. Rerun the comparable calculations.

## Part 2 — Documentation

A detailed draft is provided in Final_Project_Documentation.md and includes abstract, introduction, problem statement, objectives, tools, dataset, methodology, Python/Oracle implementation, dashboard explanation, reported findings, conclusion, future scope, and references.

Existing documentation problems:
- README.md is stale and contradictory: says Step 1 only, later says Steps 2/3 not started, and says Power BI is unavailable despite the implementation files and PBIX being present.
- docs/STEP_4_PowerBI_Build_Guide.md says Power BI is not installed and PBIX pending, which conflicts with present PBIX and previous Power BI session.
- reports/step3_sql_validation_report.md still says PENDING ORACLE EXECUTION.
- Notebook has five cells, no saved execution counts, and no cell outputs. It wraps the Python script but does not show recorded results.
- Step 2 report contains results, but this audit did not rerun the script.

## Part 3 — Final deliverables checklist

### Present in inspected Project_HCL folder
- [x] Original dataset: data/raw/data.csv
- [x] Cleaned dataset: data/processed/online_retail_cleaned.csv
- [x] Python notebook: notebooks/step2_data_cleaning_eda.ipynb (present, no saved outputs)
- [x] Python script: src/clean_and_analyze.py
- [x] Oracle SQL scripts: sql/step3/00_schema.sql through 03_validation.sql
- [x] ER/star design: embedded in docs/STEP_1_Project_Definition.md; standalone image not confirmed
- [x] Data quality report: reports/data_quality_report.md (recorded values; rerun recommended)
- [x] Power BI PBIX: power_bi/Sales_Performance_Dashboard.pbix
- [x] Step 1 actual screenshots: downloaded CSV in raw folder, CSV opened in Excel, and project folder in File Explorer. Step 2 PNG panels are generated figures, not screenshots of Python/Jupyter execution.

### Missing, stale, or unverified
- [ ] Actual SQL Developer validation outputs and updated SQL report; current report says pending.
- [ ] Actual Step 2 Python/Jupyter execution screenshots and Step 4 Power BI screenshots. Existing Step 2 PNG panels and Step 3 SVGs are generated report graphics, not application screenshots.
- [ ] Step 4 screenshot set: connection, imported data, full dashboard, monthly, top 10, Country, filtered slicers, drill-down.
- [ ] Executed notebook with saved outputs.
- [ ] Reconcile monthly/top-ten/Country between Python, Oracle, Power BI.
- [ ] Align transaction/average KPI definitions; confirm top-performing-product card.
- [ ] Record slicer and drill-down tests.
- [ ] Category mapping if mandatory; must be an authentic cited source.
- [ ] Updated README and Power BI guide.
- [ ] Final documentation reviewed.
- [ ] GitHub repository: prepared for publication; data CSVs and local-path screenshots excluded from this public copy.
- [ ] Demo video: not found/confirmed.
- [ ] Final archive/submission package: not found.

## Required real Power BI screenshots

Save actual captures in reports/power_bi_screenshots/:

1. Oracle connection/Navigator showing the successful schema/view selection; conceal credentials.
2. Imported data showing detail view fields and row count.
3. Full dashboard at readable zoom with all cards, charts, and slicers.
4. Monthly sales chart with axis and measure visible.
5. Top 10 product chart sorted descending; show Top N filter if possible.
6. Country performance chart titled Country, not Region.
7. Dashboard with a date range and one Country/Product selected, showing filtered visuals/cards; clear the filters afterward.
8. Drill-down state showing a lower level (Year > Quarter > Month) and drill control.
9. KPI validation view with full-precision values and explicitly named definitions.

Generated charts/SVGs are useful report figures but must not be described as proof of Power BI interface actions.

## Part 4 — Examiner-style evaluation

Strengths: real public transaction data; raw and cleaned files; comprehensible Python pipeline; data quality report; Oracle schema/query scripts; a PBIX; and an observed cross-tool row-count/net-sales comparison.

Material gaps:
1. Rerun Python and save executed notebook outputs; confirm row, missing, duplicate, and KPI counts.
2. Execute Oracle validation SQL in SQL Developer and save actual results, including counts, sales, flags, and orphan check.
3. Compare monthly, Top 10, and Country outputs across tools with identical filters/rounding.
4. Fix and document transaction/average KPI definitions; confirm Top Performing Product card and formats.
5. Test date/Country/product slicers and drill-up/down across intended visuals.
6. Capture actual Power BI screenshots.
7. Replace stale README and Step 4 guide status.
8. Add category only from a documented source or obtain approval to substitute Product for Category.
9. Add GitHub/demo details only if instructor requires them; neither was found during this folder audit.

**Examiner decision:** Provisional/incomplete evidence. The row-count and net-sales match is encouraging, but not all mandatory criteria have been verified. Do not claim full completion until the items above are resolved.

## Suggested final submission structure

    Project_HCL/
    ├── README.md
    ├── requirements.txt
    ├── data/
    │   ├── raw/data.csv
    │   └── processed/online_retail_cleaned.csv
    ├── docs/
    │   ├── Final_Project_Documentation.md
    │   ├── DATA_SOURCE.md
    │   └── ER_Diagram.png
    ├── notebooks/step2_data_cleaning_eda.ipynb
    ├── src/clean_and_analyze.py
    ├── sql/step3/
    │   ├── 00_schema.sql
    │   ├── 01_load_dimensions_fact.sql
    │   ├── 02_queries_views.sql
    │   └── 03_validation.sql
    ├── power_bi/
    │   ├── Sales_Performance_Dashboard.pbix
    │   └── sales_dashboard_measures.dax
    ├── reports/
    │   ├── data_quality_report.md
    │   ├── step3_sql_validation_report.md
    │   ├── eda_charts/
    │   └── power_bi_screenshots/
    ├── presentation/demonstration_video.mp4
    └── .gitignore

## Fastest remaining order

1. Rerun Python; save notebook outputs and reconfirm quality report.
2. Run Oracle validation; update pending SQL report with real outputs.
3. Align dashboard transaction and average KPIs; check top-product card.
4. Compare monthly, Top 10, and Country results; test slicers and drill-down.
5. Capture real Power BI screenshots.
6. Update README/Step 4 guide and include final documentation.
7. Add demo video/GitHub link if required by your instructor.




