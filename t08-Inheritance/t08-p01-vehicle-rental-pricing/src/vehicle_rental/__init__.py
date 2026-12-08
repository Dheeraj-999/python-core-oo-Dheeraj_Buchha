"""Run the vehicle rental sample."""

from .vehicles import Bike, Car

__all__ = ["Bike", "Car", "main"]


def main() -> None:
    """Print the sample rental costs."""
    print(Car("Swift").rent_cost(3))
    print(Bike("Splendor").rent_cost(3))


if __name__ == "__main__":
    main()
