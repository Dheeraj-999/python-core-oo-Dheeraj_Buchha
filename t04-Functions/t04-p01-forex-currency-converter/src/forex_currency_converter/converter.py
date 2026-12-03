"""Convert monetary amounts using a configurable currency rate table."""

from __future__ import annotations

from collections.abc import Mapping
from math import isfinite

DEFAULT_RATES: dict[str, float] = {"USD": 1.0, "INR": 83.0}


def convert(
    amount: float,
    from_cur: str = "USD",
    to_cur: str = "INR",
    rates: Mapping[str, float] | None = None,
    *,
    fee_pct: float = 0.0,
) -> float:
    """Convert an amount through USD, add an optional fee, and round to cents.

    Rate values are currency units per one USD. A positive ``fee_pct`` is
    charged on the converted amount.
    """
    selected_rates = DEFAULT_RATES if rates is None else rates
    if not isfinite(amount):
        raise ValueError("amount must be a finite number")
    if from_cur not in selected_rates or to_cur not in selected_rates:
        raise ValueError("Both currencies must be present in the rate table")

    from_rate = selected_rates[from_cur]
    to_rate = selected_rates[to_cur]
    if (
        not isfinite(from_rate)
        or not isfinite(to_rate)
        or from_rate <= 0
        or to_rate <= 0
    ):
        raise ValueError("Currency rates must be finite positive numbers")
    if not isfinite(fee_pct) or fee_pct < 0:
        raise ValueError("fee_pct must be a finite non-negative number")

    converted = amount / from_rate * to_rate
    return round(converted * (1 + fee_pct / 100), 2)


if __name__ == "__main__":
    print(f"{convert(100):.2f}")
    print(f"{convert(100, fee_pct=1.5):.2f}")
