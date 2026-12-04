"""Account model with a type-only dependency on transactions."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .transactions import Transaction


@dataclass
class Account:
    """Store transaction references without importing them at runtime."""

    # This relation is needed by static analysis, not module initialization.
    transactions: list[Transaction] = field(default_factory=list)
