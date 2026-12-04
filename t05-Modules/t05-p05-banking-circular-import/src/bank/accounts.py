"""Account model for the shared-types solution."""

from dataclasses import dataclass, field

from .types import Transaction


@dataclass
class Account:
    """An account holds transactions without importing the posting module."""

    transactions: list[Transaction] = field(default_factory=list)
