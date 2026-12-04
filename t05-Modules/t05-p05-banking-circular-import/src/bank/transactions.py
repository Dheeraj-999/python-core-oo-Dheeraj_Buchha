"""Transaction operations for the shared-types solution."""

from .accounts import Account
from .types import Transaction


def post_transaction(account: Account, amount: float) -> Transaction:
    """Create and record a transaction for an account."""
    transaction = Transaction(amount)
    account.transactions.append(transaction)
    return transaction
