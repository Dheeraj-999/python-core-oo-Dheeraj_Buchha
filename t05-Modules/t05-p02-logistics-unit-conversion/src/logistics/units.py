"""Distance and weight conversions with a guarded command-line interface."""

import argparse
from collections.abc import Sequence

KM_TO_MILES = 0.621371
KG_TO_LB = 2.20462


def km_to_miles(kilometers: float) -> float:
    """Convert kilometers to miles."""
    return kilometers * KM_TO_MILES


def kg_to_lb(kilograms: float) -> float:
    """Convert kilograms to pounds."""
    return kilograms * KG_TO_LB


def main(argv: Sequence[str] | None = None) -> None:
    """Convert a numeric value from the selected supported unit."""
    parser = argparse.ArgumentParser(description="Convert logistics units.")
    parser.add_argument("value", type=float)
    parser.add_argument("unit", choices=("km", "kg"))
    args = parser.parse_args(argv)

    # Keep command-line formatting consistent regardless of the input unit.
    # The conversion functions remain independently usable by importing code.
    if args.unit == "km":
        print(f"{km_to_miles(args.value):.2f} miles")
    else:
        print(f"{kg_to_lb(args.value):.2f} lb")


if __name__ == "__main__":
    main()
