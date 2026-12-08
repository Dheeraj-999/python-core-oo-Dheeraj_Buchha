"""Employee record with human-readable and developer-readable output."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True, repr=False)
class Employee:
    """An immutable employee directory record."""

    emp_id: int
    name: str
    dept: str
    salary: int

    def __post_init__(self) -> None:
        if self.emp_id <= 0:
            raise ValueError("emp_id must be positive")
        if not self.name.strip():
            raise ValueError("name must not be empty")
        if not self.dept.strip():
            raise ValueError("dept must not be empty")
        if self.salary < 0:
            raise ValueError("salary must not be negative")

    def __str__(self) -> str:
        """Return the format used in user-facing lists."""
        return f"{self.name} ({self.emp_id}) - {self.dept}"

    def __repr__(self) -> str:
        """Return an unambiguous representation for debugging."""
        return (
            f"Employee(emp_id={self.emp_id!r}, name={self.name!r}, "
            f"dept={self.dept!r}, salary={self.salary!r})"
        )
