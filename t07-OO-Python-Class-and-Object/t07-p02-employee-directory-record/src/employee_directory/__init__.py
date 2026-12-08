"""Print an employee record in user-facing and debugging formats."""

from .employee import Employee

__all__ = ["Employee", "main"]


def main() -> None:
    """Run the sample employee directory scenario."""
    employee = Employee(101, "Asha", "Engineering", 80000)
    print(employee)
    print(repr(employee))


if __name__ == "__main__":
    main()
