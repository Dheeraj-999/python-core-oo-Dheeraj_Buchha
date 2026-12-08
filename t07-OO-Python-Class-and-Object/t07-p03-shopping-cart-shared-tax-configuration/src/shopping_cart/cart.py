"""Shopping cart with a class-wide tax rate and computed totals."""

from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CartItem:
    """One line item in a shopping cart."""

    name: str
    price: float
    qty: int

    @property
    def line_total(self) -> float:
        """Return the price multiplied by the quantity."""
        return self.price * self.qty


class Cart:
    """A cart that shares one GST rate across every instance."""

    TAX_RATE = 0.18

    def __init__(self) -> None:
        self.items: list[CartItem] = []

    def add_item(self, name: str, price: float, qty: int) -> None:
        """Add a validated item to the cart."""
        if not name or not name.strip():
            raise ValueError("Item name must not be empty")
        if price < 0:
            raise ValueError("Price must not be negative")
        if qty <= 0:
            raise ValueError("Quantity must be positive")
        self.items.append(CartItem(name.strip(), price, qty))

    @classmethod
    def from_items(cls, items: Iterable[tuple[str, float, int]]) -> "Cart":
        """Build a cart from ``(name, price, quantity)`` tuples."""
        cart = cls()
        for name, price, qty in items:
            cart.add_item(name, price, qty)
        return cart

    @staticmethod
    def format_money(value: float) -> str:
        """Format a monetary value with two decimal places."""
        return f"{value:.2f}"

    @property
    def subtotal(self) -> float:
        """Return the sum of all line totals before tax."""
        return sum(item.line_total for item in self.items)

    @property
    def tax(self) -> float:
        """Return tax calculated from the shared class rate."""
        return self.subtotal * self.TAX_RATE

    @property
    def total(self) -> float:
        """Return the subtotal plus tax."""
        return self.subtotal + self.tax
