"""Run the multi-country tax calculator sample."""

from decimal import Decimal

from money_value import Money  # type: ignore[import-untyped]

from .policies import (
    CaliforniaSalesTax,
    IndiaGST,
    TaxPolicy,
    UaeVat,
    UnknownRegionError,
    register,
    tax_for,
)

__all__ = [
    "CaliforniaSalesTax",
    "IndiaGST",
    "TaxPolicy",
    "UaeVat",
    "UnknownRegionError",
    "main",
    "register",
    "tax_for",
]


def main() -> None:
    """Print tax for the same amount in three regions."""
    print(tax_for("IN", Money(Decimal(1000), "INR")))
    print(tax_for("AE", Money(Decimal(1000), "AED")))
    print(tax_for("US-CA", Money(Decimal(1000), "USD")))


if __name__ == "__main__":
    main()
