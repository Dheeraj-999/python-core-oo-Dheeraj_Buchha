"""Build a cart and print its computed totals."""

from .cart import Cart, CartItem

__all__ = ["Cart", "CartItem", "main"]


def main() -> None:
    """Run the sample shopping cart scenario."""
    cart = Cart.from_items([("Pen", 10, 5), ("Notebook", 50, 2)])
    print(cart.subtotal, cart.tax, cart.total)


if __name__ == "__main__":
    main()
