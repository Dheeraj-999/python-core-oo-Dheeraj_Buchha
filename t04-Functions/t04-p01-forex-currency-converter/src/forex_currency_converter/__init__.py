"""Forex currency conversion package."""

from .converter import convert


def main() -> None:
    """Run the converter examples."""
    print(f"{convert(100):.2f}")
    print(f"{convert(100, fee_pct=1.5):.2f}")


__all__ = ["convert", "main"]
