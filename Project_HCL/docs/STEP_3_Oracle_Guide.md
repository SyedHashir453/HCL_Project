# Step 3 guide: Oracle SQL implementation

## Schema

The cleaned CSV has 16 columns: eight source fields plus Python-generated flags and calendar fields. The scripts use those exact fields. Source: data/processed/online_retail_cleaned.csv.

The design stages the CSV as text and then loads a small star schema:

    DIM_DATE      1 ──< FACT_SALES >── 1 DIM_PRODUCT
    DIM_CUSTOMER  1 ──< FACT_SALES >── 1 DIM_COUNTRY
    DIM_PRODUCT   1 ── 0..1 PRODUCT_CATEGORY_MAP

DIM_DATE contains one row per calendar date. DIM_PRODUCT contains stock-code/description pairs. DIM_CUSTOMER contains each provided customer ID plus key 0 for missing IDs. DIM_COUNTRY has country names. FACT_SALES has one row per cleaned invoice line.

InvoiceNo repeats across multiple lines, so it is not a row-level primary key. SALES_LINE_KEY is a generated primary key. Foreign keys link each fact row to its date, product, customer, and country dimensions.

## SQL files and run order

1. sql/step3/00_schema.sql creates the staging table, dimensions, fact table, constraints, indexes, and empty category map. Run once.
2. Import the cleaned CSV into STG_ONLINE_RETAIL.
3. sql/step3/01_load_dimensions_fact.sql fills dimensions and fact table. Run once after verifying staging row count.
4. sql/step3/02_queries_views.sql contains KPIs, EDA queries, and Power BI views.
5. sql/step3/03_validation.sql checks row counts, totals, flags, and foreign keys.

The scripts use identity columns and require Oracle 12c or later. Do not rerun the one-time load script on populated tables; it appends rows.

## Import with Oracle SQL Developer

1. Open SQL Developer and connect to your Oracle schema. Use the same connection for the scripts.
2. Open 00_schema.sql in a worksheet and choose Run Script (F5). Oracle's worksheet guide explains Run Script and query output: https://docs.oracle.com/en/database/oracle/sql-developer/24.3/rptug/sql-developer-concepts-usage.html
3. In Connections, refresh the schema and expand Tables. Right-click STG_ONLINE_RETAIL, choose Import Data, and select data/processed/online_retail_cleaned.csv.
4. Select delimited/CSV, comma delimiter, double-quote text qualifier, UTF-8 encoding, and first row contains column names. Confirm the preview and map every CSV header to the same-named staging field. The staging columns are VARCHAR2, so the wizard does not guess date, numeric, or Boolean formats.
5. Finish import and wait for success. Run SELECT COUNT(*) FROM STG_ONLINE_RETAIL;. Expected count: 536641 data rows. If it differs, stop and correct the import.
6. Open 01_load_dimensions_fact.sql with the same connection and run with F5. It sets decimal parsing, parses ISO timestamps, loads the dimensions and fact rows, then commits.
7. Run 02_queries_views.sql. To execute one query, put the cursor in it and press Ctrl+Enter. To run the full script and create views, press F5. Worksheet reference: https://docs.oracle.com/en/database/oracle/sql-developer-vscode/25.2/sqdnx/using-sql-worksheet.html
8. Run 03_validation.sql. Do not start the next project step until expected counts and totals match and orphan count is zero.

The Import Data wizard supports delimited CSV files into an existing table. Reference: https://docs.oracle.com/en/database/oracle/sql-developer/24.3/rptug/sql-developer-dialogs.html

## Data types and interpretation

- InvoiceNo, StockCode, Description, and Country use VARCHAR2; invoice numbers are identifiers.
- Quantity is NUMBER(10,0), allowing negative returns.
- UnitPrice is NUMBER(12,4); SalesAmount is NUMBER(18,2), allowing large line totals.
- InvoiceDate is text in staging and parsed into TIMESTAMP in the fact table. Input format: YYYY-MM-DD HH24:MI:SS.
- CustomerID is nullable. Rows without it use DIM_CUSTOMER.CUSTOMER_KEY=0; no artificial customer ID is created.
- SalesAmount is imported from Python's Quantity x UnitPrice. The two negative-unit-price rows remain in the fact but are marked invalid and excluded from sales totals.
- Negative quantity and cancellation rows are retained and reduce net sales.

## Queries and unavailable categories

The query file includes net sales, regular invoice count, average net sales per regular invoice, average valid line sales, monthly trend, country performance, top 10 products, product totals, category totals after mapping, and product rankings within country using DENSE_RANK.

The source has Country, not Region, so Country is the geographic comparison. There is no product category column. PRODUCT_CATEGORY_MAP is created empty. Populate it only from a documented source or instructor-approved mapping. Until then category queries return no totals; do not invent categories.

## Python comparison targets

These are expected comparison values, not Oracle results:
- Staging rows: 536641
- Fact rows: 536641
- Valid sales rows: 536639; excluded negative-price rows: 2
- Positive-quantity sales: GBP 10642110.80
- Return value: GBP 893979.73
- Net sales: GBP 9748131.07
- Distinct regular invoices: 20726
- Missing CustomerID rows: 135037
- Negative-quantity rows: 10587
- Cancellation invoice rows: 9251
- Negative-unit-price rows: 2
- Invalid dates: 0

Round currency to two decimals when comparing with Python.

## Screenshot checklist for SQL evidence

Save these screenshots separately in reports/screenshots/step3 after each operation:

1. Oracle SQL Developer connected to your schema, with the connection name visible. Do not include passwords or connection secrets.
2. Schema objects created: Connections pane expanded to show STG_ONLINE_RETAIL, the four DIM tables, FACT_SALES, and PRODUCT_CATEGORY_MAP.
3. CSV import setup: Import Data wizard showing the cleaned CSV, UTF-8/delimited settings, header mapping, and preview.
4. Import success and staging count query result showing 536641 rows.
5. Dimension/fact load success, followed by SELECT COUNT(*) FROM FACT_SALES showing 536641.
6. KPI query result showing SQL_NET_SALES_GBP, regular order count, and average values.
7. Monthly sales and country sales query results.
8. Top 10 products and product ranking query results.
9. Power BI views created, shown under the Views list in Connections.
10. Final validation result: stage/fact counts, Python-to-SQL totals matching, and ORPHAN_FACT_ROWS = 0.

For category-wise sales, capture a result only after a real category mapping has been loaded. Until then, document that the source has no category column; do not use invented categories.
