"""Tax policies registered by region and calculated with the Money value object."""

from collections.abc import Callable
from decimal import ROUND_HALF_UP, Decimal

from money_value import Money  # type: ignore[import-untyped]


class UnknownRegionError(Exception):
    """Raised when no tax policy is registered for a region."""


class TaxPolicy:
    """Base class for a regional tax rule.

    A subclass only needs to set ``rate`` as a decimal fraction.
    """

    rate: Decimal = Decimal(0)

    def tax(self, amount: Money) -> Money:
        """Return the tax on an amount in the same currency."""
        # Keep two decimal places, the normal precision for money.
        value = (amount.amount * self.rate).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        return Money(value, amount.currency)


# One place maps a region code to the policy class that handles it.
_REGISTRY: dict[str, type[TaxPolicy]] = {}


def register(region: str) -> Callable[[type[TaxPolicy]], type[TaxPolicy]]:
    """Register a policy class for a region code."""

    def decorator(policy_class: type[TaxPolicy]) -> type[TaxPolicy]:
        _REGISTRY[region.upper()] = policy_class
        return policy_class

    return decorator


@register("IN")
class IndiaGST(TaxPolicy):
    """India GST at eighteen percent."""

    rate = Decimal("0.18")


@register("AE")
class UaeVat(TaxPolicy):
    """UAE VAT at five percent."""

    rate = Decimal("0.05")


@register("US-CA")
class CaliforniaSalesTax(TaxPolicy):
    """California state sales tax at seven point two five percent."""

    rate = Decimal("0.0725")


def tax_for(region: str, amount: Money) -> Money:
    """Look up a region's policy and return the tax amount."""
    key = region.upper()
    try:
        policy_class = _REGISTRY[key]
    except KeyError:
        supported = ", ".join(sorted(_REGISTRY))
        raise UnknownRegionError(
            f"Unknown region: {region}. Use: {supported}"
        ) from None
    return policy_class().tax(amount)
