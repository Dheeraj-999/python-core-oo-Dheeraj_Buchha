"""Build and apply reusable price-adjustment rules."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from math import isfinite

PriceRule = Callable[[float], float]


def percent_off(pct: float) -> PriceRule:
    """Return a rule that reduces a price by ``pct`` percent."""
    if not isfinite(pct) or not 0 <= pct <= 100:
        raise ValueError("pct must be a finite number between 0 and 100")

    def apply(price: float) -> float:
        return price * (1 - pct / 100)

    return apply


def flat_off(amount: float) -> PriceRule:
    """Return a rule that subtracts a fixed amount from a price."""
    if not isfinite(amount) or amount < 0:
        raise ValueError("amount must be a finite non-negative number")

    def apply(price: float) -> float:
        return price - amount

    return apply


def min_price(floor: float) -> PriceRule:
    """Return a rule that raises any lower price to ``floor``."""
    if not isfinite(floor) or floor < 0:
        raise ValueError("floor must be a finite non-negative number")

    def apply(price: float) -> float:
        return max(price, float(floor))

    return apply


def apply_discounts(price: float, rules: Iterable[PriceRule]) -> float:
    """Apply each price rule in order and return the final price."""
    if not isfinite(price) or price < 0:
        raise ValueError("price must be a finite non-negative number")

    for rule in rules:
        price = rule(price)
    return price


if __name__ == "__main__":
    discount_rules = [percent_off(10), flat_off(100), min_price(500)]
    print(apply_discounts(2000.0, discount_rules))
    print(apply_discounts(550.0, discount_rules))
