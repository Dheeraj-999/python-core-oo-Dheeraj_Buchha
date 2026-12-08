"""Run the patient record default-factory sample."""

from .records import Patient

__all__ = ["Patient", "main"]


def main() -> None:
    """Show that each patient owns an independent allergies list."""
    first = Patient("Asha", 34)
    first.allergies.append("penicillin")

    second = Patient("Ravi", 41)

    # The second patient must not see the first patient's allergy.
    print(first)
    print(second.allergies)


if __name__ == "__main__":
    main()
