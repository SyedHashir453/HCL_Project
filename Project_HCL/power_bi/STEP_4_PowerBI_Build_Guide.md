# Step 4 — Power BI dashboard build guide

## Current status

Power BI Desktop is not currently installed or available on this computer, so a `.pbix` cannot yet be created or tested. The Oracle database contains the validated view `VW_POWERBI_SALES_DETAIL`. Do not use the three pre-aggregated query outputs as if they were transaction-level fact tables.

**Important source limitation:** The Online Retail CSV has `Country`; it has no Region or Product Category field. The Oracle `PRODUCT_CATEGORY_MAP` table was intentionally left empty pending an authentic mapping. Therefore a real category visual or category slicer cannot be created from current source fields without an approved, documented category mapping. The dashboard guide below uses Country for geography. Keep the category visual/slicer pending until a legitimate mapping is supplied or an alternative scope is approved.

## 1. Install/open Power BI Desktop

Install Power BI Desktop from Microsoft's official download or Microsoft Store. In Power BI Desktop, select **Help > About** and check whether it is 64-bit. The current Oracle connector in Microsoft documentation supports Import mode and can use the bundled managed Oracle provider in current releases; follow the option shown in your installed version. Microsoft documents enabling the bundled provider in **File > Options and settings > Options > Preview features**, then restarting, if it is not enabled by default. The bundled provider is/was preview depending on release. Official reference: https://learn.microsoft.com/en-us/power-bi/connect-data/desktop-connect-oracle-database

## 2. Connect and import the correct view

1. Start the Oracle database service/container and confirm SQL Developer can connect to service `FREEPDB1`.
2. Power BI Desktop: **Home > Get data > More… > Database > Oracle database > Connect**.
3. Server: `localhost:1521/FREEPDB1` (Easy Connect service format). Leave Database blank unless the dialog requires it.
4. Select **Import** mode.
5. Authentication: **Database**. Username: `HCL_STUDENT`. Enter your own Oracle password into the Power BI dialog; do not place it in a project file.
6. In Navigator, expand the `HCL_STUDENT` schema and select only `VW_POWERBI_SALES_DETAIL`. Use **Transform Data** first to inspect column types, then **Close & Apply**.
7. Verify rows/columns in Power Query preview; no data source error should appear. Expected fact row count: 536,641. The view contains flags; measures below restrict sales calculations to `IS_VALID_SALES_LINE = "Y"`.

If Power BI reports provider/driver errors, confirm the Desktop version and Oracle provider settings first. Microsoft's current connector guidance describes the built-in managed provider and the alternative Oracle Client for Microsoft Tools (OCMT); if needed install the 64-bit OCMT only from Oracle's official website, matching 64-bit Power BI. Avoid downloading drivers from third-party sites.

## 3. Set column types and create measures

In Power Query set `INVOICE_TIMESTAMP` to Date/Time, `QUANTITY` to Whole Number, `UNIT_PRICE` and `SALES_AMOUNT` to Decimal Number, and invoice/stock/customer/country codes to Text. In report/model view select `SALES_AMOUNT` and set currency formatting to GBP. Add measures from `sales_dashboard_measures.dax` using **Modeling > New measure**. Enter measures one at a time, without the `--` comments or measure blocks that are not currently being added. Set sales measures to Currency GBP with two decimal places; order/product counts to whole numbers.

Average Sales means **Net Sales GBP / Total Regular Orders**, not average line amount. Under the matching Oracle/Python definition, the expected value is GBP 470.33. This value should be verified in a card after load; do not treat it as a separate SQL validation pass unless queried.

## 4. One-page report layout and fields

Use a 16:9 page, white/light background, dark navy headings, one blue accent, and consistent GBP formats. Suggested top row: five KPI cards (Net Sales GBP, Total Regular Orders, Average Sales per Regular Order GBP, Top Performing Product, Total Products). Below: monthly line chart and top 10 product horizontal bar chart. Bottom: country sales bar chart and sales distribution donut/bar chart.

- KPI cards: measures above.
- Monthly trend: Line chart; X-axis `YEAR_MONTH`, Y-axis `[Net Sales GBP]`. `YEAR_MONTH` is YYYY-MM text, which sorts chronologically. Add `CAL_YEAR`, `CAL_QUARTER`, then `YEAR_MONTH` to the X-axis hierarchy if using drill-down; enable the visual drill controls.
- Top 10 products: Clustered bar chart; axis `PRODUCT_NAME` (or `STOCK_CODE` for unique product identities), value `[Net Sales GBP]`; visual filters pane > `STOCK_CODE` > Filter type **Top N** > Top 10 by `[Net Sales GBP]` > Apply filter. Sort descending.
- Geographic performance: Bar chart; axis `COUNTRY_NAME`, value `[Net Sales GBP]`. Label it **Country**, not Region.
- Sales distribution: Donut or bar chart; legend `Sales Line Type`, values `[Absolute Valid Line Sales Value GBP]`. This compares absolute valid positive-sale and return/correction line value; cancellations are separately labeled. Title it **Valid line value by transaction type**, not sales revenue. Excluded invalid lines have zero in this measure.
- Slicers: Date (`INVOICE_TIMESTAMP` in Between mode), Country (`COUNTRY_NAME`), Product (`PRODUCT_NAME` or `STOCK_CODE`). The requested Product Category slicer remains unavailable until a source-backed category map is supplied.

## 5. Slicer interactions and drill-down

1. Select a slicer, then **Format > Edit interactions**.
2. Check that each chart shows the filter icon (not the crossed-out icon); KPI cards should also respond.
3. Test one country, a date range, and one product; verify every intended visual changes, then clear filters.
4. For monthly drill-down use the hierarchy `CAL_YEAR > CAL_QUARTER > YEAR_MONTH`; enable the drill-down button in the chart header and test both drill down and drill up. Do not claim daily drill-down because the view exposes only the invoice timestamp and calendar fields listed.

## 6. Verification before saving

- Detail view should import 536,641 rows.
- Card `[Net Sales GBP]` should show GBP 9,748,131.07 when all slicers are cleared.
- Card `[Total Regular Orders]` should show 20,726 when all slicers are cleared.
- `[Average Sales per Regular Order GBP]` should show GBP 470.33.
- Verify all sales visuals use `[Net Sales GBP]` unless their title explicitly says gross/absolute amount.
- The SQL validation report recorded row and net sales checks as PASS. Recheck the current view in Power BI before claiming dashboard validation.

Save as `Project_HCL\power_bi\Sales_Performance_Dashboard.pbix`. Do not publish to the Power BI Service for this local academic deliverable; publishing would require service sign-in and database refresh/gateway planning.

## Deliverables/status

Prepared: DAX measures and this build guide. Pending: install/open Power BI Desktop, connect/import, add the appropriate category source or approve an alternate scope, build/test interactions, and save the `.pbix`. Do not mark Step 4 complete until those are done.