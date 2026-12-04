"""Inventory availability helpers."""


def is_in_stock(quantity: int) -> bool:
    """Return whether a product has at least one unit available."""
    return quantity > 0
