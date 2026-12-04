"""Shared banking models used across account and transaction operations."""

from dataclasses import dataclass


@dataclass
class Transaction:
    """A transaction record shared by account and posting modules."""

    amount: float
