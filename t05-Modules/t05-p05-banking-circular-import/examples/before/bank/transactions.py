"""Broken transactions module: imports Account while accounts is initializing."""

from bank.accounts import Account


class Transaction:
    account: Account
