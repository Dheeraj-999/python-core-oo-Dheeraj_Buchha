"""Stripe payment provider."""


def charge(amount: float) -> str:
    """Return a Stripe charge confirmation."""
    return f"Charged {amount:g} via stripe"
