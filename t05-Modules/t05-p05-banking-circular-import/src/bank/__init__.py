"""Banking package using an extracted shared transaction type."""

from .accounts import Account


def main() -> None:
    """Confirm the corrected account package can be imported."""
    print("OK")


__all__ = ["Account", "main"]
