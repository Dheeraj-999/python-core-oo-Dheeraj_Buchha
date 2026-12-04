"""Transaction model with a type-only dependency on accounts."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .accounts import Account


@dataclass
class Transaction:
    """Associate a transaction with an account without a runtime import."""

    account: Account | None = None
