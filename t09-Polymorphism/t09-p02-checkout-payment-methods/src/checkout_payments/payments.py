"""Payment methods joined only by a shared ``pay`` method."""


class CardPayment:
    """Card payment with a two percent processing fee."""

    FEE_RATE = 0.02

    def __init__(self, card_number: str) -> None:
        self.card_number = card_number

    def pay(self, amount: float) -> str:
        """Charge the amount and report the fee."""
        fee = amount * self.FEE_RATE
        last_four = self.card_number[-4:]
        return f"Card ****{last_four} charged {amount:.2f} (fee {fee:.2f})"


class UpiPayment:
    """UPI payment with no processing fee."""

    def __init__(self, upi_id: str) -> None:
        self.upi_id = upi_id

    def pay(self, amount: float) -> str:
        """Pay the amount through the UPI ID."""
        return f"UPI {self.upi_id} paid {amount:.2f} (fee 0.00)"


class WalletPayment:
    """Wallet payment that deducts from a stored balance."""

    def __init__(self, balance: float) -> None:
        self.balance = balance

    def pay(self, amount: float) -> str:
        """Debit the wallet when enough balance is available."""
        if amount > self.balance:
            raise ValueError("Insufficient wallet balance")
        self.balance -= amount
        return f"Wallet debited {amount:.2f} (balance left {self.balance:.2f})"


def checkout(methods: list[object], amount: float) -> list[str]:
    """Run every payment method that provides a ``pay`` method.

    This is duck typing: the function never checks the class of each
    method. If the object can ``pay``, it is accepted.
    """
    results: list[str] = []
    for method in methods:
        results.append(method.pay(amount))  # type: ignore[attr-defined]
    return results
