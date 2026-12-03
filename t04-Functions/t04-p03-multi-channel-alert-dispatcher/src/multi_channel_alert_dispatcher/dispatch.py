"""Create one alert dispatch record for each recipient."""

from __future__ import annotations

DispatchRecord = dict[str, object]
_RESERVED_FIELDS = {"channel", "to", "msg", "priority"}


def notify(
    channel: str,
    message: str,
    *recipients: str,
    priority: str = "normal",
    **metadata: object,
) -> list[DispatchRecord]:
    """Return a dispatch record per recipient with copied metadata."""
    conflicts = _RESERVED_FIELDS.intersection(metadata)
    if conflicts:
        names = ", ".join(sorted(conflicts))
        raise ValueError(f"Metadata cannot replace dispatch fields: {names}")

    return [
        {
            "channel": channel,
            "to": recipient,
            "msg": message,
            "priority": priority,
            **metadata,
        }
        for recipient in recipients
    ]


if __name__ == "__main__":
    print(
        notify(
            "sms",
            "Server down",
            "ops1",
            "ops2",
            priority="high",
            region="south",
        )
    )
