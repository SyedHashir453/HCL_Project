# Step 3 Oracle SQL validation report

Status: PENDING ORACLE EXECUTION. The scripts are prepared, but no Oracle database connection is available in this workspace. No Oracle execution results are claimed.

Run the import and SQL checks in docs/STEP_3_Oracle_Guide.md. Save the actual results below before proceeding to Step 4.

## Expected comparison values from Python (not Oracle results)

| Check | Expected |
|---|---:|
| Staging row count | 536641 |
| Fact row count | 536641 |
| Valid sales lines | 536639 |
| Excluded negative-price lines | 2 |
| Positive-quantity sales | GBP 10642110.80 |
| Return value | GBP 893979.73 |
| Net sales | GBP 9748131.07 |
| Regular positive non-cancellation invoices | 20726 |
| Missing customer ID fact rows | 135037 |
| Negative quantity lines | 10587 |
| Cancellation invoice rows | 9251 |
| Orphan fact rows | 0 |

## Actual Oracle outputs (complete after execution)

- Actual staging rows: pending
- Actual fact rows: pending
- Actual valid rows: pending
- Actual SQL net sales: pending
- Python-to-Oracle total match: pending
- Orphan fact rows: pending
- Final validation: pending

The validations pass only when row counts match, SQL net sales equals GBP 9748131.07 after rounding to two decimals, stage/fact totals agree, and orphan fact count is zero.

Category sales needs an authentic product-category mapping. Country is used for geographic analysis because the dataset has no Region column.
