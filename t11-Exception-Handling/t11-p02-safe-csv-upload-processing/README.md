# Safe CSV Upload Processing with Clean-up

## Problem Description

Process a payment CSV where each row has `id,amount`. Collect row-level failures
as `(line_number, message)` and keep going. Use `with` and `try`/`finally` to
guarantee that the file is closed and a temporary lock is removed. Define
`InvalidAmountError`.

## Industry Scenario

Finance uploads CSV files of payments. One bad row must not stop the others, and
the file must always be closed and the temporary lock removed, even on failure.

## Design

- `parse_amount()` converts text to an integer and raises `InvalidAmountError`
  with the original `ValueError` chained.
- Each row is handled in its own `try`, so a bad row is recorded and skipped.
- `with path.open(...)` guarantees the file handle is closed.
- `try`/`finally` guarantees the lock file is removed on every path.
- Line numbers count the header as line 1, so `2,abc` is reported as line 3.

## Sample Input

`payments.csv`:

```text
id,amount
1,100
2,abc
3,300
```

## Sample Output

```text
{'processed': 2, 'failed': [(3, 'invalid amount: abc')], 'total': 400}
```

## Concepts Used

- Partial-failure handling
- Custom exceptions with `raise ... from`
- `with` for automatic file closing
- `try`/`finally` for guaranteed clean-up
- Continuing after a row-level error

## How to Run

```bash
cd t11-Exception-Handling/t11-p02-safe-csv-upload-processing
uv run csv-demo
```

## Learning Outcome

Learned to separate per-row failures from fatal failures and to guarantee
resource clean-up no matter how processing ends.
