"""Savings account domain object with balance invariants."""

from decimal import Decimal

Number = Decimal | int | float | str


def as_money(value: Number) -> Decimal:
    """Convert a numeric value to Decimal without binary float noise."""
    if isinstance(value, Decimal):
        return value
    return Decimal(str(value))


class Account:
    """A bank account that rejects invalid and overdrawn withdrawals."""

    def __init__(self, owner: str, balance: Number = 0) -> None:
        if not owner or not owner.strip():
            raise ValueError("Owner must not be empty")
        opening_balance = as_money(balance)
        if opening_balance < 0:
            raise ValueError("Opening balance must not be negative")
        self._owner = owner.strip()
        self._balance = opening_balance

    @property
    def owner(self) -> str:
        """Return the account owner's name."""
        return self._owner

    @property
    def balance(self) -> Decimal:
        """Return the current balance."""
        return self._balance

    def deposit(self, amount: Number) -> Decimal:
        """Add a positive amount and return the new balance."""
        value = as_money(amount)
        if value <= 0:
            raise ValueError("Amount must be positive")
        self._balance += value
        return self._balance

    def withdraw(self, amount: Number) -> Decimal:
        """Remove a positive amount when sufficient funds are available."""
        value = as_money(amount)
        if value <= 0:
            raise ValueError("Amount must be positive")
        if value > self._balance:
            raise ValueError("Insufficient balance")
        self._balance -= value
        return self._balance
