"""Run the mixed payment checkout sample."""

from .payments import CardPayment, UpiPayment, WalletPayment, checkout

__all__ = ["CardPayment", "UpiPayment", "WalletPayment", "checkout", "main"]


def main() -> None:
    """Pay one amount with three different methods."""
    methods = [
        CardPayment("1234"),
        UpiPayment("asha@upi"),
        WalletPayment(balance=700),
    ]
    print(checkout(methods, 500))


if __name__ == "__main__":
    main()
