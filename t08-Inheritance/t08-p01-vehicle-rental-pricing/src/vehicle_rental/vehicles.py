"""Vehicle classes for a small rental pricing system."""


class Vehicle:
    """Base class that stores common rental details."""

    def __init__(self, name: str, daily_rate: int) -> None:
        # Every vehicle needs a name and a daily rate.
        self.name = name
        self.daily_rate = daily_rate

    def rent_cost(self, days: int) -> int:
        """Return the total rental cost for the given number of days."""
        if days <= 0:
            raise ValueError("Days must be positive")

        # Base calculation is the same for all vehicles.
        return self.daily_rate * days


class Car(Vehicle):
    """Car rental with a fixed insurance charge per day."""

    INSURANCE_PER_DAY = 300

    def __init__(self, name: str, daily_rate: int = 2000) -> None:
        # super() reuses the base class setup.
        super().__init__(name, daily_rate)

    def rent_cost(self, days: int) -> int:
        """Add car insurance to the base rental cost."""
        base_cost = super().rent_cost(days)
        insurance_cost = self.INSURANCE_PER_DAY * days
        return base_cost + insurance_cost


class Bike(Vehicle):
    """Bike rental with no extra insurance cost."""

    def __init__(self, name: str, daily_rate: int = 500) -> None:
        super().__init__(name, daily_rate)
