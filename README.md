# python-core-oo-Dheeraj_Buchha

# Topic 3 — Comprehensions

Focus: expressing filter, transform and group operations concisely, and
knowing when a generator is the better choice.

## Problems

| #   | Problem                                                                               | Comprehension Focus                        | Difficulty   |
| --- | ------------------------------------------------------------------------------------- | ------------------------------------------ | ------------ |
| 3.1 | [In-Stock Product Listing](t03-p01-in-stock-product-listing/)                         | List comprehension with filter             | Easy         |
| 3.2 | [Department-wise Salary Revision](t03-p02-department-wise-salary-revision/)           | Dict comprehension for bulk updates        | Easy         |
| 3.3 | [Suspicious IP Extraction from Server Logs](t03-p03-suspicious-ip-extraction/)        | Set and dict comprehensions                | Intermediate |
| 3.4 | [Cinema Seat Availability Grid](t03-p04-cinema-seat-availability-grid/)               | Nested comprehensions and `zip(*grid)`     | Intermediate |
| 3.5 | [Memory-Efficient Revenue Aggregation](t03-p05-memory-efficient-revenue-aggregation/) | Generator expression vs list comprehension | Hard         |

## Choosing the Right Form

| Goal                      | Use                  | Result             |
| ------------------------- | -------------------- | ------------------ |
| Build a reusable list     | List comprehension   | Eager `list`       |
| Build a mapping           | Dict comprehension   | Eager `dict`       |
| Build a unique collection | Set comprehension    | Eager `set`        |
| Flatten a 2D structure    | Nested comprehension | Single flat result |
| One-pass aggregation      | Generator expression | Lazy iterator      |

Rule of thumb: use a comprehension when the result is the point; use a
generator expression when the result is consumed once and the data is large.

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t03-p01-in-stock-product-listing
uv run python -m in_stock_products.listing
```

## Learning Outcomes

- Filter and transform records in a single readable expression.
- Build dictionaries from existing mappings without mutating them.
- Deduplicate and count log events with set and dict comprehensions.
- Flatten 2D data and compute row/column aggregates.
- Choose lazy generators to keep memory flat on large inputs.
