"""Immutable bank events with JSON round-trip support and replay."""

from collections.abc import Iterable
from dataclasses import asdict, dataclass
from typing import Any


class UnknownEventError(Exception):
    """Raised when an event dictionary names an unregistered type."""


@dataclass(frozen=True, slots=True, kw_only=True)
class Deposited:
    """Money added to an account."""

    account_id: str
    amount: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Withdrawn:
    """Money removed from an account."""

    account_id: str
    amount: int


Event = Deposited | Withdrawn

# The registry maps a stored type name back to its event class.
_EVENT_TYPES: dict[str, type[Deposited] | type[Withdrawn]] = {
    "Deposited": Deposited,
    "Withdrawn": Withdrawn,
}


def to_dict(event: Event) -> dict[str, Any]:
    """Serialize an event with a type tag for the event store."""
    return {"type": type(event).__name__, **asdict(event)}


def from_dict(data: dict[str, Any]) -> Event:
    """Rebuild an event using the type registry."""
    payload = dict(data)
    type_name = payload.pop("type", None)

    event_class = _EVENT_TYPES.get(type_name)
    if event_class is None:
        raise UnknownEventError(f"Unknown event type: {type_name}")

    return event_class(**payload)


def replay(events: Iterable[Event]) -> int:
    """Derive the current balance by folding events in order."""
    balance = 0
    for event in events:
        if isinstance(event, Deposited):
            balance += event.amount
        elif isinstance(event, Withdrawn):
            balance -= event.amount
    return balance
