"""Run the validated order sample."""

from .orders import LineItem, Order

__all__ = ["LineItem", "Order", "main"]


def main() -> None:
    """Print a valid order total, then show rejected invalid data."""
    order = Order(
        "O1",
        [LineItem("P1", 2, 499.0), LineItem("P2", 1, 150.0)],
    )
    print(order.total)

    try:
        Order("O2", [LineItem("P2", 0, 150.0)])
    except ValueError as error:
        print(f"ValueError: {error}")


if __name__ == "__main__":
    main()
