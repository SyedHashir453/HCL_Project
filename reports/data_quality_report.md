# Step 2 - Data quality and EDA report

## Source and cleaning
- Original data.csv shape: 541,909 rows x 8 columns.
- Exact duplicate rows identified and removed: 5,268; no other rows dropped.
- Cleaned data shape: 536,641 rows x 16 columns including derived fields.
- Source missing counts: {"InvoiceNo": 0, "StockCode": 0, "Description": 1454, "Quantity": 0, "InvoiceDate": 0, "UnitPrice": 0, "CustomerID": 135080, "Country": 0}
- Missing source-field counts after cleaning: {"InvoiceNo": 0, "StockCode": 0, "Description": 1454, "Quantity": 0, "InvoiceDate": 0, "UnitPrice": 0, "CustomerID": 135037, "Country": 0}
- Dates parsed using month/day/year and exported as YYYY-MM-DD HH:MM:SS.
- Identifiers are kept as strings where leading zeroes, letters, or cancellation prefixes may matter; Quantity and CustomerID are nullable integers; UnitPrice is numeric; InvoiceDate is parsed to a datetime before ISO export.
- Missing CustomerID and Description retained; missing values are not imputed.

## Quality findings and decisions
- Negative-quantity rows retained: 10,587; treated as returns/corrections and subtracted from net sales.
- Cancellation invoices (InvoiceNo starts C): 9,251; retained.
- Negative UnitPrice rows retained and flagged, excluded from SalesAmount: 2.
- Zero UnitPrice rows retained: 2,510.
- Invalid dates: 0.
- Valid lines used in sales analysis: 536,639.
- Dataset provides Country, not Region, and has no Sales column. SalesAmount = Quantity x UnitPrice, in GBP as specified by the source dataset.

## KPIs
- Positive-quantity sales: GBP 10,642,110.80
- Return value: GBP 893,979.73
- Net sales: GBP 9,748,131.07
- Distinct valid invoices including cancellations: 25,898
- Distinct non-cancellation invoices with positive quantities: 20,726
- Net sales per regular invoice (net sales divided by regular invoice count): GBP 470.33
- Average valid line sales: GBP 18.17

## Top 10 products by net sales
StockCode                        Description  SalesAmount
      DOT                     DOTCOM POSTAGE    206245.48
    22423           REGENCY CAKESTAND 3 TIER    164459.49
    47566                      PARTY BUNTING     98243.88
   85123A WHITE HANGING HEART T-LIGHT HOLDER     97659.94
   85099B            JUMBO BAG RED RETROSPOT     92175.79
    23084                 RABBIT NIGHT LIGHT     66661.63
     POST                            POSTAGE     66230.64
    22086     PAPER CHAIN KIT 50'S CHRISTMAS     63715.24
    84879      ASSORTED COLOUR BIRD ORNAMENT     58792.42
    79321                      CHILLI LIGHTS     53746.66

## Monthly net sales (GBP)
YearMonth
2010-12      746723.61
2011-01      558448.56
2011-02      497026.41
2011-03      682013.98
2011-04     492367.841
2011-05       722094.1
2011-06      689977.23
2011-07     680156.991
2011-08      703510.58
2011-09    1017596.682
2011-10     1069368.23
2011-11      1456145.8
2011-12      432701.06

## Top countries by net sales (GBP)
Country
United Kingdom    8189252.304
Netherlands         284661.54
EIRE                262993.38
Germany             221509.47
France              197317.11
Australia           137009.77
Switzerland          56363.05
Spain                54756.03
Belgium              40910.96
Sweden               36585.41

## Oracle loading notes
InvoiceNo and StockCode remain text to preserve prefixes and alphanumeric codes. CustomerID is a nullable whole number. InvoiceDate is formatted as YYYY-MM-DD HH:MM:SS and can be converted with TO_TIMESTAMP(value, 'YYYY-MM-DD HH24:MI:SS'). Blank CSV fields mean missing values. Retain cancellation and return flags in downstream analysis.
