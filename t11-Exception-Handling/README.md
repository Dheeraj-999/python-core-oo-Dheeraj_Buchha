# Topic 11 — Exception Handling

## Focus

Handling errors deliberately, with clean-up guarantees, custom exception types,
exception chaining and grouped errors.

## Problems

| # | Problem | Exception Focus | Difficulty |
| - | ------- | --------------- | ---------- |
| 11.1 | [ATM Withdrawal Flow](t11-p01-atm-withdrawal-flow/) | `try`/`except`/`else` and specific exceptions | Easy |
| 11.2 | [Safe CSV Upload Processing with Clean-up](t11-p02-safe-csv-upload-processing/) | Partial failures and guaranteed clean-up | Intermediate |
| 11.3 | [Consistent API Error Responses](t11-p03-consistent-api-error-responses/) | Hierarchies, chaining and safe responses | Hard |
| 11.4 | [Bulk Customer Import with ExceptionGroup](t11-p04-bulk-customer-import/) | Aggregated failures and `except*` | Hard |
| 11.5 | [Order Fulfillment with Rollback of Completed Steps](t11-p05-order-fulfillment-saga/) | Compensating transactions | Hard |

## Exception Techniques

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Catch only expected input errors | `try`/`except`/`else` | `atm_withdraw()` |
| Guarantee clean-up | `try`/`finally` and `with` | CSV file and lock removal |
| Report every bad row | Per-row `try` | `process_csv()` |
| Model domain failures | Custom exception classes | `AppError`, `InvalidAmountError` |
| Preserve the original cause | `raise ... from` | `ServiceUnavailable` from `TimeoutError` |
| Avoid leaking internals | Generic 500 mapping | `to_response()` |
| Aggregate many failures | `ExceptionGroup` | `import_customers()` |
| Handle failures by type | `except*` | `except* ValueError` |
| Undo completed work | Saga compensation | `run_saga()` |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t11-Exception-Handling/t11-p01-atm-withdrawal-flow
uv run atm-demo
```

## Learning Outcomes

- Catch only the exceptions that are expected.
- Guarantee resource clean-up with `with` and `finally`.
- Keep batch jobs running after row-level failures.
- Build consistent, client-safe error contracts.
- Preserve causes with `raise ... from` while hiding internals.
- Report every problem at once with `ExceptionGroup` and `except*`.
- Roll back completed steps with compensating transactions.
