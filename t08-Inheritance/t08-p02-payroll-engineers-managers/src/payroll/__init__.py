"""Run the payroll inheritance sample."""

from .employees import Employee, Engineer, Manager

__all__ = ["Employee", "Engineer", "Manager", "main"]


def main() -> None:
    """Print the sample monthly pay values."""
    print(Engineer("Asha", 80000, bonus_pct=10).monthly_pay())
    print(Manager("Ravi", 100000, team_size=5).monthly_pay())


if __name__ == "__main__":
    main()
