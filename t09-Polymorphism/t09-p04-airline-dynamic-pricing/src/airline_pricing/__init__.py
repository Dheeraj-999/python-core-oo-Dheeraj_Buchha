"""Run the airline dynamic pricing sample."""

from .strategies import EarlyBird, LastMinute, Loyalty, PricingStrategy, price

__all__ = [
    "EarlyBird",
    "LastMinute",
    "Loyalty",
    "PricingStrategy",
    "main",
    "price",
]


def main() -> None:
    """Price one fare with three composed strategies."""
    final_price = price(
        5000,
        context={"days_to_departure": 3, "tier": "Gold"},
        strategies=[EarlyBird(), LastMinute(), Loyalty()],
    )
    print(final_price)


if __name__ == "__main__":
    main()
