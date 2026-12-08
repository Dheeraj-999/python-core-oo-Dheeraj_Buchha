"""Run the ATM withdrawal sample."""

from .atm import atm_withdraw

__all__ = ["atm_withdraw", "main"]


def main() -> None:
    """Try one valid, one non-numeric and one oversized withdrawal."""
    print(atm_withdraw(2000, "500"))
    print(atm_withdraw(2000, "abc"))
    print(atm_withdraw(2000, "2500"))


if __name__ == "__main__":
    main()
