"""Run the retail product catalog sample."""

from dataclasses import FrozenInstanceError

from .catalog import Product

__all__ = ["Product", "main"]


def main() -> None:
    """Sort products by price and show that records cannot be changed."""
    items = [
        Product("P3", "Mouse", 499),
        Product("P1", "Keyboard", 1299),
        Product("P2", "Cable", 99),
    ]

    # Sorting uses a key function so product records stay untouched.
    print([product.name for product in sorted(items, key=lambda p: p.price)])

    try:
        items[0].price = 1  # type: ignore[misc]
    except FrozenInstanceError as error:
        print(f"FrozenInstanceError: {error}")


if __name__ == "__main__":
    main()
