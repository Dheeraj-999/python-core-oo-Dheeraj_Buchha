"""
Problem 2.3: Multi-Warehouse Stock Consolidation

Merge two warehouse stock dictionaries by summing quantities per SKU.
Return the merged view plus SKUs at or below the reorder level, sorted.

A dict is the natural choice: the SKU is the key and the quantity is the
value, so lookups and updates are O(1) on average.
"""

from __future__ import annotations


def consolidate_stock(
    wh_a: dict[str, int],
    wh_b: dict[str, int],
    reorder_level: int,
) -> dict[str, dict[str, int] | list[str]]:
    """Merge warehouse stock and return low-stock SKUs."""
    # Copy wh_a so the caller's original dictionary is never mutated.
    merged: dict[str, int] = dict(wh_a)

    for sku, qty in wh_b.items():
        # get(sku, 0) handles SKUs that exist in only one warehouse.
        # Unlike Counter addition, this keeps zero-quantity SKUs in the report.
        merged[sku] = merged.get(sku, 0) + qty

    # Keep only SKUs that have hit the reorder threshold, sorted for stable output.
    low_stock = sorted([sku for sku, qty in merged.items() if qty <= reorder_level])

    return {"merged": merged, "low_stock": low_stock}


if __name__ == "__main__":
    wh_a = {"SKU1": 10, "SKU2": 0, "SKU3": 5}
    wh_b = {"SKU1": 4, "SKU3": 2, "SKU4": 9}
    reorder_level = 7

    result = consolidate_stock(wh_a, wh_b, reorder_level)
    print(f"merged = {result['merged']}")
    print(f"low_stock = {result['low_stock']}")
