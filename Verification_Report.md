# Final Verification Report

**Audit date:** 15 December 2026  
**Audit decision:** Provisional; not all acceptance criteria are verified.

## Evidence inspected

Project files inspected in the Desktop Project_HCL folder: raw/cleaned CSV presence, Python script, notebook, Step 2 report, Oracle SQL scripts, SQL validation report, Power BI DAX file, PBIX file, README, Power BI build guide, and screenshots/chart assets. The notebook has no saved execution counts or cell outputs. The SQL validation report explicitly says Oracle execution is pending.

The following result was observed in a Power BI DAX query during the prior project session:

| Comparison | CSV | Oracle detail view | Result |
|---|---:|---:|---|
| Row count | 536,641 | 536,641 | Match |
| SalesAmount total | GBP 9,748,131.07 | GBP 9,748,131.07 | Match |

This is direct evidence of those two totals in that loaded Power BI model. It is not a substitute for running the Oracle validation script or checking other summaries.

## Results recorded in the Step 2 report (not independently rerun in this audit)

| Measure | Reported value |
|---|---:|
| Original rows | 541,909 |
| Exact duplicate rows removed | 5,268 |
| Cleaned rows | 536,641 |
| Missing descriptions retained | 1,454 |
| Missing CustomerID retained | 135,037 |
| Negative quantity rows retained | 10,587 |
| Cancellation rows retained | 9,251 |
| Negative unit-price rows flagged | 2 |
| Valid sales lines | 536,639 |
| Positive sales | GBP 10,642,110.80 |
| Return value | GBP 893,979.73 |
| Net sales | GBP 9,748,131.07 |
| Regular positive non-cancellation invoices | 20,726 |
| Net sales per regular invoice | GBP 470.33 |

## Open verification items

1. Rerun Python and save executed notebook outputs; compare the regenerated quality report to the table above.
2. Execute sql/step3/03_validation.sql in SQL Developer and save actual results for staging/fact rows, valid rows, sales totals, exception counts, and orphan count. Update the report currently marked pending.
3. Compare monthly sales, Top 10 products, and Country totals from Python against Oracle SQL query output and Power BI visuals with the same scope and rounding.
4. Resolve the KPI mismatch: the earlier Power BI card used distinct all-invoice count (displayed about 26K), while the Step 2 report uses 20,726 regular orders. The earlier average card showed GBP 376.38; regular-order net average is reported as GBP 470.33. Align, relabel, and recalculate.
5. Confirm the Top Performing Product card exists and is correct.
6. Test date, Country, and product slicers on intended visuals; verify drill-down and drill-up.
7. Capture actual Power BI screenshots for connection, imported view, full report, monthly, Top 10, Country, filtered slicers, and drill-down. Existing Step 2 PNG panels and Step 3 SVGs are generated report graphics, not application screenshots. The actual Step 2 execution screenshots are also missing.
8. The category visual/slicer cannot be verified or produced from current source because there is no category field or mapping. Country is available; Region is not.
9. Add an actual demo recording and GitHub repository/link if required. Neither was found in the inspected project directory; neither has been created by this audit.

## Examiner assessment

**Strengths:** Real public data; raw/cleaned CSVs; Python code and quality report; Oracle schema and query scripts; PBIX; observed CSV/Oracle total reconciliation.

**Material gaps:** Oracle SQL validation is still marked pending; notebook execution is not recorded; transaction/average KPI definitions conflict; monthly/top-product/Country cross-tool comparisons and slicer/drill tests are not documented; Power BI screenshots, actual demo video, and GitHub remote are missing/not verified.

**Conclusion:** A substantial project draft with one important reconciliation verified. Do not claim complete acceptance until the open verification items are resolved.


