"""Broken accounts module: imports a transaction before defining Account."""

from bank.transactions import Transaction


class Account:
    transactions: list[Transaction]
