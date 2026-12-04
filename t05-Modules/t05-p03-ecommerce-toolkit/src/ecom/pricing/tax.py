"""Tax calculations."""


def gst(amount: float, gst_rate: float = 0.18) -> float:
    """Return the GST amount for a price and fractional tax rate."""
    # Rates are fractional (0.18 means 18%), matching common API conventions.
    # This helper returns tax only; callers decide how to combine it.
    return amount * gst_rate
