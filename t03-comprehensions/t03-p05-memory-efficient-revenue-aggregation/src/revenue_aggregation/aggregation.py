"""
Problem 3.5: Memory-Efficient Revenue Aggregation

A finance job crashed with an out-of-memory error while summing a million-row
order file with a list comprehension. The fix was a generator expression.

Both versions compute the same total. The difference is memory:
- the list comprehension materialises every matching amount at once
- the generator expression yields one amount at a time and stays lazy
"""

from __future__ import annotations

import tracemalloc
from collections.abc import Callable

ORDER_COUNT = 1_000_000
AMOUNT_CYCLE = 2_000
REVENUE_THRESHOLD = 1_000


def total_revenue_with_list(n: int) -> int:
    """Sum matching order amounts using a list comprehension."""
    # The whole result list exists in memory before sum() starts adding it up.
    return sum(
        [i % AMOUNT_CYCLE for i in range(n) if i % AMOUNT_CYCLE > REVENUE_THRESHOLD]
    )


def total_revenue_with_generator(n: int) -> int:
    """Sum matching order amounts using a generator expression."""
    # sum() pulls one value at a time, so no million-element list is allocated.
    return sum(
        i % AMOUNT_CYCLE for i in range(n) if i % AMOUNT_CYCLE > REVENUE_THRESHOLD
    )


def measure_peak_memory(calculate: Callable[[int], int], n: int) -> tuple[int, float]:
    """Return the calculated total and the peak memory in mebibytes."""
    tracemalloc.start()  # Start a fresh trace so earlier work is not counted
    total = calculate(n)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()  # Release tracing state before the next measurement

    return total, peak_bytes / (1024 * 1024)


if __name__ == "__main__":
    list_total, list_peak = measure_peak_memory(total_revenue_with_list, ORDER_COUNT)
    generator_total, generator_peak = measure_peak_memory(
        total_revenue_with_generator,
        ORDER_COUNT,
    )

    # Both approaches must produce exactly the same revenue.
    print(f"Total revenue (amount > {REVENUE_THRESHOLD}): {list_total}")
    print(f"List comprehension peak memory : {list_peak:.2f} MB")
    print(f"Generator expression peak memory: {generator_peak:.2f} MB")
    print(f"Totals match: {list_total == generator_total}")
