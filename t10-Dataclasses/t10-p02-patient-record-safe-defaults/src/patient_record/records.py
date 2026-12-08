"""Patient records with a factory default instead of a shared mutable list."""

from dataclasses import dataclass, field


@dataclass
class Patient:
    """One patient chart.

    ``default_factory=list`` creates a new list for every patient. A plain
    ``allergies: list[str] = []`` would share one list across all instances.
    """

    name: str
    age: int
    allergies: list[str] = field(default_factory=list)
