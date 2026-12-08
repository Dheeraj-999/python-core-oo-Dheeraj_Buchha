"""Run the event-sourced account sample."""

from .events import (
    Deposited,
    Event,
    UnknownEventError,
    Withdrawn,
    from_dict,
    replay,
    to_dict,
)

__all__ = [
    "Deposited",
    "Event",
    "UnknownEventError",
    "Withdrawn",
    "from_dict",
    "main",
    "replay",
    "to_dict",
]


def main() -> None:
    """Replay events and print their JSON-ready dictionaries."""
    events: list[Event] = [
        Deposited(account_id="A1", amount=500),
        Withdrawn(account_id="A1", amount=200),
    ]

    print(replay(events))
    print([to_dict(event) for event in events])

    # Round-trip check: rebuilding an event must equal the original object.
    assert from_dict(to_dict(events[0])) == events[0]


if __name__ == "__main__":
    main()
