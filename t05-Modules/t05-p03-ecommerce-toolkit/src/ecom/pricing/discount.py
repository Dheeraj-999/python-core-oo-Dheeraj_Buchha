"""Discount calculations."""


def percentage_discount(amount: float, discount_rate: float) -> float:
    """Return the amount remaining after a fractional discount."""
    if not 0 <= discount_rate <= 1:
        raise ValueError("discount_rate must be between 0 and 1")
    return amount * (1 - discount_rate)
