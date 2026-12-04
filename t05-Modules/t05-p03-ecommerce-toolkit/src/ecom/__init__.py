"""Public e-commerce toolkit API."""

from collections.abc import Iterable

from .pricing.tax import gst


def calculate_total(items: Iterable[float], gst_rate: float = 0.18) -> float:
    """Return the sum of item prices with GST applied."""
    subtotal = sum(items)
    return subtotal + gst(subtotal, gst_rate)


__all__ = ["calculate_total"]
