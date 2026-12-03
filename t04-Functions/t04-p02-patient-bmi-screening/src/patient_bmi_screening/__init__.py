"""Patient BMI screening package."""

from .screening import bmi_and_category


def main() -> None:
    """Run the BMI screening examples."""
    print(bmi_and_category(70, 1.75))
    print(bmi_and_category(95, 1.70))


__all__ = ["bmi_and_category", "main"]
