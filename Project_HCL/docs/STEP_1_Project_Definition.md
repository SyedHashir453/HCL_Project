# Sales Performance Dashboard — Step 1: Project Definition and Design

**Student level:** Second year | **Tools:** Python (pandas), Oracle SQL, Power BI  
**Status:** Step 1 only — do not begin data cleaning, loading, or dashboard building until you have obtained and inspected the source file.

## 1. Attached project-list instructions versus your request

Your request asks for the project objective, KPIs, a real Kaggle dataset and exact download instructions, real column definitions, data quality checks, a folder structure, a problem statement, KPI formulas, and a data model. The attached workbook is a list of project choices and expected deliverables, not a dataset or a replacement for those instructions. Its row for **Sales Performance Dashboard** additionally suggests pandas cleaning; Oracle tables, joins, grouping and window functions; Power BI KPI cards, trends and regional charts; reconciliation between CSV, Oracle and Power BI; null/duplicate/negative/date checks; five or more KPIs; three slicers; and a README, data-quality report, insights summary, SQL scripts, PBIX and demo video. We use those as project expectations where they fit the real source data. Since this source has `Country`, not `Region`, use a **Country** slicer/chart. Do not claim it contains region data.

## 2. Objective and business problem

**Objective:** Build a small, reproducible sales dashboard that converts transaction-line records into trustworthy views of revenue, order activity, product demand, customer activity, country mix, and monthly movement. Use Python to profile and prepare the records, Oracle SQL to store and aggregate them, and Power BI to present the measures and filters.

**Business problem:** A retailer needs to understand when sales rise or fall, which products and markets contribute most, and how cancellations/returns affect reported sales. Raw invoice lines are difficult to interpret directly. Missing customer identifiers, repeated invoice numbers across product lines, cancellations, negative quantities and unusual prices can produce misleading totals if they are not treated consistently.

**Scope limits:** This is a historical online retailer dataset from the UK, covering 1 December 2010 to 9 December 2011. It is not current market data. The source provides unit price and quantity, not costs, discounts, tax, inventory or shipping. Therefore, this project can calculate sales value, but **cannot calculate profit, margin, discount impact, stock levels or delivery performance**. Sales value is not the retailer’s audited accounting revenue.

## 3. Recommended dataset and exact download

Use Kaggle **[E-Commerce Data by Carrie](https://www.kaggle.com/datasets/carrie1/ecommerce-data)**, the Kaggle copy of the UCI **[Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)** dataset. UCI documents 541,909 invoice-line records, the UK retailer context, the eight fields below, missing values, and a CC BY 4.0 license. The Kaggle file is commonly distributed as `data.csv` with 541,909 rows and eight columns; Kaggle’s file name/encoding can change between versions, so check the downloaded archive’s actual contents and preserve the raw file unchanged. The Kaggle listing may have its own license metadata; cite the original UCI source and follow the license shown on the exact Kaggle version you download.

**Download only:** the dataset’s `data.csv` file (or the single CSV file displayed in the Kaggle dataset’s Data Explorer). No notebook, sample, extra dataset, or generated file is needed. If Kaggle offers a ZIP, download the ZIP and extract only that CSV to `data/raw/`. Keep the original filename and do not edit the raw copy. Record the Kaggle URL, download date, dataset version, exact filename and license in your README.

**Source attribution:** Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33. Original source has CC BY 4.0; give attribution in your README/report. If the Kaggle file’s license differs or is unclear, use Kaggle’s license display and your institution’s rules before redistributing the data. Do not upload the raw file to a public repository unless its terms permit it.

## 4. Dataset grain and source columns

**One row = one product line within an invoice** (not one whole order). An invoice generally appears on multiple rows because it contains multiple products. Keep `InvoiceNo`, `StockCode`, and `CustomerID` as text identifiers; do not sum or average them.

| Exact source column | Meaning | Practical note |
|---|---|---|
| `InvoiceNo` | Invoice/order number assigned to the transaction. | Text. A leading `C` indicates a cancellation. Many product-line rows share an invoice. |
| `StockCode` | Code identifying the product/item. | Text identifier; preserve letters and leading zeroes if present. |
| `Description` | Product/item name. | Text; some records are blank and descriptions may vary for the same code. |
| `Quantity` | Number of units on this invoice line. | Numeric; negative quantities can represent returns/cancellations. |
| `InvoiceDate` | Date and time the invoice was generated. | Parse to a date-time; use date for monthly reporting. |
| `UnitPrice` | Price per unit in pounds sterling (£). | Numeric; not cost or profit. Check zero/negative and extreme values. |
| `CustomerID` | Customer number. | Identifier, not a measured quantity; missing for some lines. Retain the rows for sales totals, but exclude unknown IDs from distinct-customer counts. |
| `Country` | Country associated with the customer. | Text. The dataset does not provide city, state, or region. |

**Derived field (not in the source):** `LineAmount = Quantity × UnitPrice`, denominated in GBP. Preserve the original fields and document any renamed/derived fields. In this guide, `LineAmount` includes negative values so returns reduce net sales.

## 5. Data quality investigation plan

Report counts and examples first; do not automatically delete every suspicious row. Choose and document rules after inspecting the actual downloaded version.

1. **Missing values:** count blanks in every column, especially `CustomerID` and `Description`. Keep unknown-customer lines for sales totals; treat missing customer as unknown for customer metrics. Decide whether blank descriptions can be represented by `StockCode` for display.
2. **Duplicate rows:** identify exact duplicate line records across all eight fields. Report count and assess whether duplicate rows are repeated loads or legitimate repeated purchases. Do not remove without recording the rule.
3. **Cancellation and return handling:** compare `InvoiceNo` values starting with `C` against negative `Quantity`; inspect disagreements. Define completed-sale invoice counts separately from negative/cancelled lines. For the dashboard's net sales, retain valid returns as negative amounts; exclude cancellation invoices from completed order counts. State the rule consistently in Python, SQL and Power BI.
4. **Numeric validity:** inspect `Quantity` and `UnitPrice` for zero, negative, non-numeric, and unusually large values. Inspect `LineAmount` outliers. A negative quantity is not automatically erroneous. Decide how zero/negative unit prices are treated after inspecting samples.
5. **Date validity:** parse `InvoiceDate`, count parse failures, inspect min/max dates, and check for future/impossible dates or inconsistent formats. Confirm the source period rather than hard-coding it.
6. **Identifier integrity:** confirm invoice, stock code and customer IDs remain text; look for whitespace/format inconsistencies. Check whether each `StockCode` maps to multiple descriptions; do not silently choose one.
7. **Category consistency:** trim leading/trailing spaces and inspect country spelling/casing variants before grouping. Keep an audit of any standardization.
8. **Cross-tool reconciliation:** later, after implementation, compare raw row count, included line count and the chosen total sales figure in Python, Oracle and Power BI. The attached project list asks for totals to agree within 0.1%; document any intentional filtering and reconcile like-for-like subsets.

## 6. Problem statement (ready for proposal)

> The purpose of this academic project is to develop a sales performance dashboard using Python, Oracle SQL and Power BI from the publicly available Online Retail transaction dataset. The dataset contains product-level invoice lines from a UK-based online retailer between December 2010 and December 2011. The project will profile and prepare the source data, define consistent rules for cancellations and returns, calculate sales and order KPIs, store the prepared records in a simple Oracle star schema, and present monthly, product, customer and country views in Power BI. The dashboard will help a user identify sales trends and the products and countries contributing to net sales. Results will be validated by reconciling key counts and sales totals across Python, Oracle SQL and Power BI. Because the source contains no cost, discount, inventory or region fields, the project will not claim to measure profit, margin, discount effectiveness, stock performance or regional performance.

## 7. KPI definitions and formulas

All measures use the selected analysis period/filter context. Use GBP (£). First define a line as an eligible sales or return line under the documented data-quality rules. Treat an invoice as a completed sale only if its invoice number does not start with `C`; exclude cancellation invoices from order counts. Keep genuine negative return lines in net sales. A `C` invoice and negative quantity are related indicators but do not assume they always match: investigate the raw data and set one documented rule.

| KPI | Definition and formula | Notes |
|---|---|---|
| **Net Sales (£)** | Sum of `Quantity × UnitPrice` across eligible sale and return lines. | Negative return lines reduce the amount. This is a calculated sales value, not net profit and not necessarily accounting revenue. |
| **Gross Sales (£)** | Sum of `Quantity × UnitPrice` for eligible positive-quantity sale lines only. | Useful as a companion to net sales to show returns’ effect; define how cancellation invoices are handled and keep that rule consistent. |
| **Completed Orders** | Count of distinct `InvoiceNo` among non-cancellation sale invoices. | Do not count invoice lines. Exclude invoice numbers beginning with `C`. |
| **Units Sold** | Sum of positive `Quantity` on eligible non-cancellation sale lines. | Gross units. If showing net units, separately subtract returned units and label it clearly. |
| **Active Customers** | Count distinct non-null `CustomerID` with at least one eligible non-cancellation sale line in the selected period. | Customers with unknown IDs are omitted from this measure, not removed from sales. |
| **Average Order Value (£)** | Net sales ÷ completed orders. | Return allocation may make this less intuitive. Use gross sales ÷ completed orders if reporting a conventional pre-return AOV, and name it **Gross AOV**. Do not divide by zero. |
| **Monthly Net Sales Growth (%)** | `(Current month net sales − prior month net sales) ÷ prior month net sales × 100`. | Only calculate where prior-month sales are nonzero; show blank/undefined otherwise. Dataset spans about 13 months, so avoid implying long-term seasonality. |
| **Sales by Product / Country** | Sum of `LineAmount` grouped by product (`StockCode`) or `Country`. | Use `StockCode` as the stable product grouping; description is a label. Country replaces the workbook’s suggested region view because no region column exists. |
| **Return Value (£)** | Absolute value of the sum of negative `LineAmount` under the chosen return rule. | Display as a positive magnitude. Label the rule; cancellation handling must be audited to avoid double-counting. |

**Recommended first dashboard KPI cards (at least five):** Net Sales, Completed Orders, Units Sold, Active Customers, Average Order Value. Add Gross Sales and Monthly Net Sales Growth as useful follow-on measures. At least three slicers supported by the source are **Invoice Date**, **Country**, and **Product Category/StockCode** (choose product code or description; this source has no formal category field).

## 8. Recommended simple star schema

The source is a flat line-item table. For analytics, use one fact table with small lookup dimensions. Create generated surrogate keys in your project; they are **not source columns**. Keep `InvoiceNo` as a degenerate invoice identifier in the fact table. `FactSalesLine` grain remains one source invoice-product line.

```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_SALES_LINE : filters
    DIM_PRODUCT ||--o{ FACT_SALES_LINE : describes
    DIM_CUSTOMER ||--o{ FACT_SALES_LINE : identifies
    DIM_COUNTRY ||--o{ FACT_SALES_LINE : locates

    DIM_DATE {
        number DateKey PK
        date FullDate
        number Year
        number MonthNumber
        string MonthName
    }
    DIM_PRODUCT {
        number ProductKey PK
        string StockCode NK
        string Description
    }
    DIM_CUSTOMER {
        number CustomerKey PK
        string CustomerID NK
    }
    DIM_COUNTRY {
        number CountryKey PK
        string CountryName NK
    }
    FACT_SALES_LINE {
        number SalesLineKey PK
        number DateKey FK
        number ProductKey FK
        number CustomerKey FK
        number CountryKey FK
        string InvoiceNo DegenerateID
        number Quantity
        number UnitPriceGBP
        number LineAmountGBP
        string IsCancellation
        string IsReturn
    }
```

`SalesLineKey`, the dimension keys, and `LineAmountGBP`, `IsCancellation`, `IsReturn` are proposed generated/derived fields, not original dataset columns. Use one “Unknown” customer dimension row for missing `CustomerID` (or nullable FK if your course expects it). Keep invoice identifiers text. A classroom design can be implemented with five tables; do not add extra layers unless your instructor asks. If Oracle loading time is limited, preserve a raw staging table and build these dimensions/fact table as the first warehouse model.

## 9. Project folder structure

A starter folder structure has been created alongside this guide. Use it to keep raw source separate from derived data.

```text
Sales_Performance_Dashboard/
├── README.md
├── data/
│   ├── raw/                 # Original downloaded Kaggle CSV; never edit
│   └── processed/           # Cleaned/exported data created later
├── notebooks/               # Exploration and profiling notebook
├── src/                     # Reusable Python cleaning/validation scripts
├── sql/
│   ├── ddl/                 # Oracle table definitions
│   └── queries/             # KPI queries and views
├── power_bi/                # .pbix and dashboard screenshots
├── docs/
│   └── diagrams/            # ER/star schema source/image
├── reports/                 # Data quality and insights reports
└── presentation/            # Slides/demo material
```

## 10. Step 1 completion checklist

### Download
- [ ] Kaggle account/access as needed and open **E-Commerce Data** by Carrie.
- [ ] Download only the dataset CSV (`data.csv`; confirm the exact displayed file name/version).
- [ ] If zipped, extract the CSV and place the untouched original in `data/raw/`.
- [ ] Record the URL, version, date downloaded, filename, encoding if listed, and license; add UCI attribution.

### Create
- [ ] Use the `Sales_Performance_Dashboard/` starter folders.
- [ ] Save this Step 1 guide in the project’s `docs/` folder if you want it inside the project copy.
- [ ] Create a `README.md` containing objective, dataset citation/license, folder guide, and project limits.
- [ ] Adopt the stated problem statement and KPI rules, or record instructor-approved edits.
- [ ] Save the star-schema diagram (Mermaid in this guide is sufficient at this stage; export an image later if required).
- [ ] Keep a copy of the original Excel project-list workbook among your course materials if required by your institution; it is guidance, not data for this analysis.

### Submit for Step 1
- [ ] Problem statement.
- [ ] KPI definition sheet with formulas and treatment of returns/cancellations.
- [ ] Dataset source citation, download record and data dictionary.
- [ ] Initial data-quality investigation checklist.
- [ ] ER/star-schema diagram.
- [ ] Folder structure screenshot or project tree if your instructor asks for evidence.

**Stop here.** Step 1 is complete when you have downloaded the selected source, saved the project definition materials, and confirmed the raw file opens with the documented eight columns. Do not start Step 2 (profiling/cleaning and implementation) until then.

## Sources

- Kaggle, [E-Commerce Data](https://www.kaggle.com/datasets/carrie1/ecommerce-data).
- UCI Machine Learning Repository, [Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail) (dataset context, fields, file and license).
- Chen, D. (2015). [Online Retail, DOI 10.24432/C5BW33](https://doi.org/10.24432/C5BW33).
