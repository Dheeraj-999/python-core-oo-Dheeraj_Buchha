"""
Problem 3.2: Department-wise Salary Revision

HR approves a 10 percent raise for the Engineering department only.

A dict comprehension is the natural tool here: it builds a new mapping of
employee name to revised salary while filtering by department in the same
expression.
"""

from __future__ import annotations

from typing import TypedDict


class Employee(TypedDict):
    """An employee record used by the HR system."""

    dept: str
    salary: int


def revised_salaries(
    employees: dict[str, Employee],
    raise_percent: float = 10.0,
) -> dict[str, int]:
    """Return revised salaries for Engineering employees only."""
    # The condition keeps this a pure transform: no original records are changed.
    return {
        name: round(employee["salary"] * (1 + raise_percent / 100))
        for name, employee in employees.items()
        if employee["dept"] == "Eng"
    }


if __name__ == "__main__":
    employees: dict[str, Employee] = {
        "Asha": {"dept": "Eng", "salary": 80000},
        "Ravi": {"dept": "HR", "salary": 50000},
        "Meena": {"dept": "Eng", "salary": 90000},
    }

    print(revised_salaries(employees))
