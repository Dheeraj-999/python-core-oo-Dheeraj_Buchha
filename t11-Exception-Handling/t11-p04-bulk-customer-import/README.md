# Bulk Customer Import with ExceptionGroup

## Problem Description

Validate each customer record, collect all errors and raise one `ExceptionGroup`
at the end. Handle the group with `except*` clauses for `ValueError` and
`KeyError`. Requires Python 3.11 or newer.

## Industry Scenario

A CRM imports thousands of customer records. Users want one report listing every
problem, grouped by type, instead of failing on the first bad record.

## Design

- `validate()` checks one record and raises a typed error with the record id.
- `import_customers()` keeps a list of imported ids and a list of errors.
- Errors of different types stay separate inside one `ExceptionGroup`.
- `except* ValueError` and `except* KeyError` handle each slice of the group.
- The success list is printed before raising so the report shows both sides.
- A missing key is re-raised with a helpful message using `raise ... from None`.

## Sample Input

```python
records = [
    {"id": 1, "age": 30},
    {"id": 2, "age": -5},
    {"id": 3},
    {"id": 4, "age": "x"},
]
import_customers(records)
```

## Sample Output

```text
imported ids: [1]
ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']
KeyError group: ['id 3: missing age']
```

## Concepts Used

- `ExceptionGroup` for aggregating failures
- `except*` for grouped exception handling
- Collecting errors instead of failing fast
- Custom error messages per record
- Python 3.11+ exception groups

## How to Run

```bash
cd t11-Exception-Handling/t11-p04-bulk-customer-import
uv run import-demo
```

## Learning Outcome

Learned to finish a batch, report every problem at once and handle each error
type from a group independently.
