"""Run the bulk customer import sample."""

from .batch import import_customers, validate

__all__ = ["import_customers", "main", "validate"]


def main() -> None:
    """Import mixed-good-and-bad records and report each error type."""
    records: list[dict] = [
        {"id": 1, "age": 30},
        {"id": 2, "age": -5},
        {"id": 3},
        {"id": 4, "age": "x"},
    ]

    try:
        import_customers(records)
    except* ValueError as group:
        # except* handles one slice of the ExceptionGroup at a time.
        print("ValueError group:", [error.args[0] for error in group.exceptions])
    except* KeyError as group:
        print("KeyError group:", [error.args[0] for error in group.exceptions])


if __name__ == "__main__":
    main()
