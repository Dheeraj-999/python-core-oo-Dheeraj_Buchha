"""Exercise the Money value object."""

from decimal import Decimal

from .money import CurrencyMismatchError, Money

__all__ = ["CurrencyMismatchError", "Money", "main"]


def main() -> None:
    """Run the sample billing arithmetic scenario."""
    a = Money(Decimal("100.00"), "INR")
    b = Money(Decimal("50.50"), "INR")
    print(a + b)
    print(a * 3)
    print(sorted([a, b]))

    try:
        Money(Decimal(1), "USD") + a
    except CurrencyMismatchError as error:
        print(f"CurrencyMismatchError: {error}")


if __name__ == "__main__":
    main()
