# Memory-Efficient Revenue Aggregation

## Problem Description

A finance job crashed with an out-of-memory error while summing a million-row
order file using a list comprehension. The fix was a generator expression.

Generate 1,000,000 orders where `amount = i % 2000`. Compute the total of
amounts above 1000 using a list comprehension and a generator expression.
Measure peak memory with `tracemalloc` for both and report the difference.

## Industry Scenario

Data pipelines routinely process files larger than memory. Choosing lazy
evaluation prevents a single aggregation step from materialising the full
dataset and keeps the job within memory limits.

## Algorithm

1. Treat `range(n)` as the order stream and compute `i % 2000` as the amount.
2. Keep amounts strictly greater than 1000.
3. Sum them with a list comprehension, which builds the full matching list.
4. Repeat with a generator expression, which yields one value at a time.
5. Wrap each run in `tracemalloc.start()` / `get_traced_memory()` / `stop()`.
6. Report both totals and both peak memory values in MB.

## Sample Input

```python
n = 1_000_000
```

## Sample Output

```text
Total revenue (amount > 1000): 749250000
List comprehension peak memory : ~ 8 MB or more
Generator expression peak memory: < 0.1 MB
Totals match: True
```

The total is exact. The memory figures are indicative and depend on the
Python version, allocator and machine.

## Why a Generator Expression?

A list comprehension must hold every matching amount in memory before `sum()`
can consume it. A generator expression is lazy: it produces one value per
iteration, so peak memory stays roughly constant regardless of `n`. Use a
list when the result must be reused; use a generator for one-pass pipelines.

## Concepts Used

- List comprehensions vs generator expressions
- Lazy evaluation
- `sum()` as a consuming reduction
- `tracemalloc` for peak-memory profiling
- Streaming large datasets

## How to Run

```bash
uv run python -m revenue_aggregation.aggregation
```

## Learning Outcome

Learned lazy evaluation and memory profiling, essential for data pipelines
that cannot afford to materialise an entire dataset.
