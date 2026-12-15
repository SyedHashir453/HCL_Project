from pathlib import Path
import html
import json
import pandas as pd

ROOT=Path(__file__).resolve().parents[2]
RAW=ROOT/'data'/'raw'/'data.csv'
OUT=ROOT/'data'/'processed'
REPORT=ROOT/'reports'
CHARTS=REPORT/'eda_charts'
OUT.mkdir(parents=True,exist_ok=True)
CHARTS.mkdir(parents=True,exist_ok=True)

def chart(title, labels, values, name):
    W,L,R,T,H=1000,270,40,70,34
    height=T+H*max(1,len(labels))+30
    mx=max([abs(float(v)) for v in values] or [1]) or 1
    pw=W-L-R
    a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}">','<rect width="100%" height="100%" fill="white"/>',f'<text x="{L}" y="34" font-family="Arial" font-size="22" font-weight="bold">{html.escape(title)}</text>']
    for i,(lab,val) in enumerate(zip(labels,values)):
        y=T+i*H; v=float(val); bw=max(1,pw*abs(v)/mx)
        a += [f'<text x="{L-9}" y="{y+17}" text-anchor="end" font-family="Arial" font-size="12">{html.escape((str(lab)[:27]+'...') if len(str(lab))>27 else str(lab))}</text>',f'<rect x="{L}" y="{y}" width="{bw:.2f}" height="22" rx="3" fill="{"#b45309" if v<0 else "#2563eb"}"/>',f'<text x="{min(L+bw+8,W-145):.1f}" y="{y+16}" font-family="Arial" font-size="12">{v:,.2f}</text>']
    a.append('</svg>')
    (CHARTS/name).write_text('\n'.join(a),encoding='utf-8')

raw=pd.read_csv(RAW,encoding='latin1',dtype={'InvoiceNo':'string','StockCode':'string','CustomerID':'string'})
cols=['InvoiceNo','StockCode','Description','Quantity','InvoiceDate','UnitPrice','CustomerID','Country']
if list(raw.columns)!=cols: raise ValueError(f'Unexpected columns: {list(raw.columns)}')
n0=len(raw); missing0=raw.isna().sum(); dup=int(raw.duplicated().sum())
df=raw.drop_duplicates(keep='first').copy()
for c in ['InvoiceNo','StockCode','Description','CustomerID','Country']: df[c]=df[c].astype('string').str.strip()
df['Description']=df['Description'].replace('',pd.NA); df['CustomerID']=df['CustomerID'].replace('',pd.NA); df['Country']=df['Country'].replace('',pd.NA)
df['Quantity']=pd.to_numeric(df['Quantity'],errors='coerce').astype('Int64')
df['UnitPrice']=pd.to_numeric(df['UnitPrice'],errors='coerce')
df['InvoiceDate']=pd.to_datetime(df['InvoiceDate'],format='%m/%d/%Y %H:%M',errors='coerce')
df['CustomerID']=pd.to_numeric(df['CustomerID'],errors='coerce').astype('Int64')
df['IsCancellation']=df.InvoiceNo.str.startswith('C',na=False)
df['HasNegativeQuantity']=df.Quantity.lt(0).fillna(False)
df['HasNegativeUnitPrice']=df.UnitPrice.lt(0).fillna(False)
df['IsValidSalesLine']=df.Quantity.notna() & df.UnitPrice.notna() & df.UnitPrice.ge(0) & df.InvoiceDate.notna()
df['SalesAmount']=(df.Quantity.astype('Float64')*df.UnitPrice.astype('Float64')).where(df.IsValidSalesLine)
df['YearMonth']=df.InvoiceDate.dt.strftime('%Y-%m').astype('string')
df['InvoiceYear']=df.InvoiceDate.dt.year.astype('Int64')
df['InvoiceMonth']=df.InvoiceDate.dt.month.astype('Int64')
valid=df[df.IsValidSalesLine].copy()
positive=valid[valid.Quantity.gt(0)]
negative=valid[valid.Quantity.lt(0)]
normal=valid[(~valid.IsCancellation)&valid.Quantity.gt(0)]
net=float(valid.SalesAmount.sum()); gross=float(positive.SalesAmount.sum()); refunds=float(-negative.SalesAmount.sum())
all_inv=int(valid.InvoiceNo.nunique()); normal_inv=int(normal.InvoiceNo.nunique())
avg_inv=net/normal_inv if normal_inv else 0.0
top=(valid.groupby(['StockCode','Description'],dropna=False).SalesAmount.sum().sort_values(ascending=False).head(10).reset_index())
top['Label']=top.StockCode.fillna('')+' | '+top.Description.fillna('(missing description)')
monthly=valid.groupby('YearMonth',dropna=False).SalesAmount.sum().sort_index()
countries=valid.groupby('Country',dropna=False).SalesAmount.sum().sort_values(ascending=False).head(10)
negprice=int(df.HasNegativeUnitPrice.sum()); negqty=int(df.HasNegativeQuantity.sum()); cancel=int(df.IsCancellation.sum())
bad_dates=int(df.InvoiceDate.isna().sum()); zero=int(df.UnitPrice.eq(0).sum())
df['InvoiceDate']=df.InvoiceDate.dt.strftime('%Y-%m-%d %H:%M:%S').astype('string')
clean=OUT/'online_retail_cleaned.csv'
df.to_csv(clean,index=False,encoding='utf-8',na_rep='')
chart('Top 10 products by net sales',top.Label.tolist(),top.SalesAmount.tolist(),'top_10_products.svg')
chart('Monthly net sales',monthly.index.fillna('Unknown').tolist(),monthly.tolist(),'monthly_sales.svg')
chart('Top countries by net sales',countries.index.fillna('Unknown').tolist(),countries.tolist(),'country_sales.svg')
missing1={k:int(v) for k,v in df[cols].isna().sum().items()}
report=f"""# Step 2 - Data quality and EDA report

## Source and cleaning
- Original data.csv shape: {n0:,} rows x {len(cols)} columns.
- Exact duplicate rows identified and removed: {dup:,}; no other rows dropped.
- Cleaned data shape: {len(df):,} rows x {len(df.columns)} columns including derived fields.
- Source missing counts: {json.dumps({k:int(v) for k,v in missing0.items()})}
- Missing source-field counts after cleaning: {json.dumps(missing1)}
- Dates parsed using month/day/year and exported as YYYY-MM-DD HH:MM:SS.
- Identifiers are kept as strings where leading zeroes, letters, or cancellation prefixes may matter; Quantity and CustomerID are nullable integers; UnitPrice is numeric; InvoiceDate is parsed to a datetime before ISO export.
- Missing CustomerID and Description retained; missing values are not imputed.

## Quality findings and decisions
- Negative-quantity rows retained: {negqty:,}; treated as returns/corrections and subtracted from net sales.
- Cancellation invoices (InvoiceNo starts C): {cancel:,}; retained.
- Negative UnitPrice rows retained and flagged, excluded from SalesAmount: {negprice:,}.
- Zero UnitPrice rows retained: {zero:,}.
- Invalid dates: {bad_dates:,}.
- Valid lines used in sales analysis: {int(df.IsValidSalesLine.sum()):,}.
- Dataset provides Country, not Region, and has no Sales column. SalesAmount = Quantity x UnitPrice, in GBP as specified by the source dataset.

## KPIs
- Positive-quantity sales: GBP {gross:,.2f}
- Return value: GBP {refunds:,.2f}
- Net sales: GBP {net:,.2f}
- Distinct valid invoices including cancellations: {all_inv:,}
- Distinct non-cancellation invoices with positive quantities: {normal_inv:,}
- Net sales per regular invoice (net sales divided by regular invoice count): GBP {avg_inv:,.2f}
- Average valid line sales: GBP {float(valid.SalesAmount.mean()):,.2f}

## Top 10 products by net sales
{top[['StockCode','Description','SalesAmount']].to_string(index=False)}

## Monthly net sales (GBP)
{monthly.to_string()}

## Top countries by net sales (GBP)
{countries.to_string()}

## Oracle loading notes
InvoiceNo and StockCode remain text to preserve prefixes and alphanumeric codes. CustomerID is a nullable whole number. InvoiceDate is formatted as YYYY-MM-DD HH:MM:SS and can be converted with TO_TIMESTAMP(value, 'YYYY-MM-DD HH24:MI:SS'). Blank CSV fields mean missing values. Retain cancellation and return flags in downstream analysis.
"""
(REPORT/'data_quality_report.md').write_text(report,encoding='utf-8')
print(f'Original: {n0:,} rows x {len(cols)} columns; duplicates removed: {dup:,}')
print(f'Cleaned: {len(df):,} rows x {len(df.columns)} columns; missing customers: {int(df.CustomerID.isna().sum()):,}; missing descriptions: {int(df.Description.isna().sum()):,}')
print(f'Negative quantities retained: {negqty:,}; negative prices flagged: {negprice:,}; bad dates: {bad_dates:,}')
print(f'Positive sales GBP {gross:,.2f}; returns GBP {refunds:,.2f}; net sales GBP {net:,.2f}')
print(f'Invoices {all_inv:,}; regular positive invoices {normal_inv:,}; average per regular invoice GBP {avg_inv:,.2f}')
print('Wrote',clean,'and report/charts.')

