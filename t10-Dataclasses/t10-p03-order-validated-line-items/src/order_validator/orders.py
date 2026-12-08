"""Orders whose line items validate themselves when created."""

from dataclasses import dataclass


@dataclass
class LineItem:
    """One order line."""

    sku: str
    qty: int
    unit_price: float

    def __post_init__(self) -> None:
        # __post_init__ runs at the end of the generated __init__.
        # Reject bad data here so an invalid line item can never exist.
        if self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")
        if self.unit_price < 0:
            raise ValueError(f"unit_price must not be negative for sku {self.sku}")


@dataclass
class Order:
    """An order made of validated line items."""

    order_id: str
    items: list[LineItem]

    @property
    def total(self) -> float:
        """Return the sum of quantity times unit price."""
        return sum(item.qty * item.unit_price for item in self.items)
