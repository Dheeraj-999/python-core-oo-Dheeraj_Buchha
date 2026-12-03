"""Composable discount rules package."""

from .rules import apply_discounts, flat_off, min_price, percent_off


def main() -> None:
    """Run the discount pipeline examples."""
    rules = [percent_off(10), flat_off(100), min_price(500)]
    print(apply_discounts(2000.0, rules))
    print(apply_discounts(550.0, rules))


__all__ = ["apply_discounts", "flat_off", "main", "min_price", "percent_off"]
