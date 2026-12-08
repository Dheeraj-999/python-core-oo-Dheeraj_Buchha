"""Payroll classes that extend shared employee behavior."""


class Employee:
    """Base employee with a name and base salary."""

    def __init__(self, name: str, base_salary: float) -> None:
        self.name = name
        self.base_salary = base_salary

    def monthly_pay(self) -> float:
        """Return the base monthly pay."""
        return float(self.base_salary)


class Engineer(Employee):
    """Engineer pay includes a performance bonus percentage."""

    def __init__(self, name: str, base_salary: float, bonus_pct: float) -> None:
        # Reuse the parent constructor instead of duplicating fields.
        super().__init__(name, base_salary)
        self.bonus_pct = bonus_pct

    def monthly_pay(self) -> float:
        """Add the engineer bonus to the base pay."""
        base_pay = super().monthly_pay()
        bonus = base_pay * (self.bonus_pct / 100)
        return base_pay + bonus


class Manager(Employee):
    """Manager pay includes an allowance per direct report."""

    TEAM_ALLOWANCE = 2000

    def __init__(self, name: str, base_salary: float, team_size: int) -> None:
        super().__init__(name, base_salary)
        self.team_size = team_size

    def monthly_pay(self) -> float:
        """Add team allowance to the base pay."""
        base_pay = super().monthly_pay()
        allowance = self.team_size * self.TEAM_ALLOWANCE
        return base_pay + allowance
