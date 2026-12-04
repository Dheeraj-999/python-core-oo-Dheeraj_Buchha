"""Razorpay payment provider."""


def charge(amount: float) -> str:
    """Return a Razorpay charge confirmation."""
    return f"Charged {amount:g} via razorpay"
