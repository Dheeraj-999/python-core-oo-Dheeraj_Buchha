# Multi-Warehouse Stock Consolidation

## Problem Description

A retailer keeps stock counts per SKU in two warehouses. Merge the two
dictionaries by summing quantities per SKU, then return SKUs at or below a
reorder level, sorted.

## Industry Scenario

Inventory systems constantly merge stock views from multiple locations.
The SKU is a natural key, which makes a dictionary the right collection for
fast lookups and safe partial updates.

## Algorithm

1. Copy warehouse A into `merged` so the caller's dictionary is untouched.
2. Walk warehouse B and add each quantity with `merged.get(sku, 0) + qty`.
3. `get(sku, 0)` handles SKUs that exist in only one warehouse.
4. Filter `merged` for quantities `<= reorder_level`.
5. Sort the low-stock SKU list for stable reporting.

## Sample Input

```python
wh_a = {'SKU1': 10, 'SKU2': 0, 'SKU3': 5}
wh_b = {'SKU1': 4, 'SKU3': 2, 'SKU4': 9}
reorder_level = 7
```

## Sample Output

```text
merged = {'SKU1': 14, 'SKU2': 0, 'SKU3': 7, 'SKU4': 9}
low_stock = ['SKU2', 'SKU3']
```

## Why a Dict?

A dict maps each SKU to its quantity in **O(1)** average time. It also keeps
the merge logic simple and preserves insertion order for readable reports.
Note that `Counter` addition drops zero or negative counts, so `dict.get()` is
used here to keep out-of-stock SKUs visible.

## Concepts Used

- Dictionary merging
- `dict.get()` for safe lookups
- Iteration over `.items()`
- Filtering and sorting
- Inventory reporting logic

## How to Run

```bash
uv run python -m warehouse_stock.consolidation
```

## Learning Outcome

Learned to consolidate inventory data with dictionaries and generate reorder
alerts from a merged stock view without mutating the source data.
