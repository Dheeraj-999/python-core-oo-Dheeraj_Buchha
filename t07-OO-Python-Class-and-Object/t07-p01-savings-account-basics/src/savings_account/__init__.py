"""Create and exercise a savings account."""

from .account import Account

__all__ = ["Account", "main"]


def main() -> None:
    """Run the sample account scenario."""
    account = Account("Asha", 1000)
    account.deposit(500)
    account.withdraw(200)
    print(account.balance)

    try:
        account.withdraw(5000)
    except ValueError as error:
        print(f"ValueError: {error}")


if __name__ == "__main__":
    main()
