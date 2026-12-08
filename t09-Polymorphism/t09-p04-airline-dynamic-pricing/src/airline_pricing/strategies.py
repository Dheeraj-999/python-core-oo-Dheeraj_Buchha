"""Airline fare rules composed as independent pricing strategies."""

from abc import ABC, abstractmethod


class PricingStrategy(ABC):
    """One fare adjustment rule."""

    @abstractmethod
    def adjust(self, price: float, context: dict) -> float:
        """Return the price after applying the rule, or the same price.

        A strategy that does not apply returns ``price`` unchanged. This
        keeps rule composition simple: every rule can always be called.
        """


class LastMinute(PricingStrategy):
    """Add forty percent when departure is within seven days."""

    def adjust(self, price: float, context: dict) -> float:
        days = context.get("days_to_departure", 0)
        if days <= 7:
            return price * 1.40
        return price


class EarlyBird(PricingStrategy):
    """Take off fifteen percent when departure is more than sixty days away."""

    def adjust(self, price: float, context: dict) -> float:
        days = context.get("days_to_departure", 0)
        if days > 60:
            return price * 0.85
        return price


class Loyalty(PricingStrategy):
    """Take off five percent for Gold tier travellers."""

    def adjust(self, price: float, context: dict) -> float:
        tier = str(context.get("tier", "")).lower()
        if tier == "gold":
            return price * 0.95
        return price


def price(base: float, context: dict, strategies: list[PricingStrategy]) -> float:
    """Apply each applicable strategy to the base fare in order."""
    current = base
    for strategy in strategies:
        current = strategy.adjust(current, context)
    return current
