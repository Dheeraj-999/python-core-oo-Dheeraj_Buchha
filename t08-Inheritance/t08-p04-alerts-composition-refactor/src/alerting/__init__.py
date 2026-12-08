"""Run the alert composition sample."""

from .alerts import (
    Alert,
    Channel,
    EmailAlert,
    EmailChannel,
    Normal,
    Priority,
    SlackAlert,
    SlackChannel,
    SmsAlert,
    SmsChannel,
    Urgent,
    UrgentEmailAlert,
    UrgentSlackAlert,
    UrgentSmsAlert,
    run_checks,
)

__all__ = [
    "Alert",
    "Channel",
    "EmailAlert",
    "EmailChannel",
    "Normal",
    "Priority",
    "SlackAlert",
    "SlackChannel",
    "SmsAlert",
    "SmsChannel",
    "Urgent",
    "UrgentEmailAlert",
    "UrgentSlackAlert",
    "UrgentSmsAlert",
    "main",
]


def main() -> None:
    """Run checks and print sample composed alerts."""
    run_checks()

    print(Alert(channel=SmsChannel(), priority=Urgent()).send("Disk full"))
    print(Alert(channel=EmailChannel(), priority=Normal()).send("Weekly report"))


if __name__ == "__main__":
    main()
