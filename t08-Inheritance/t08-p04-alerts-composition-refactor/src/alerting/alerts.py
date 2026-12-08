"""Alerting system showing inheritance explosion and composition refactor."""


# -------------------------
# Inheritance-based version
# -------------------------


class EmailAlert:
    """Basic email alert."""

    def send(self, message: str) -> str:
        return f"EMAIL[NORMAL]: {message}"


class SmsAlert:
    """Basic SMS alert."""

    def send(self, message: str) -> str:
        return f"SMS[NORMAL]: {message}"


class SlackAlert:
    """Basic Slack alert."""

    def send(self, message: str) -> str:
        return f"SLACK[NORMAL]: {message}"


class UrgentEmailAlert(EmailAlert):
    """Urgent email alert."""

    def send(self, message: str) -> str:
        return f"EMAIL[URGENT]: {message}"


class UrgentSmsAlert(SmsAlert):
    """Urgent SMS alert."""

    def send(self, message: str) -> str:
        return f"SMS[URGENT]: {message}"


class UrgentSlackAlert(SlackAlert):
    """Urgent Slack alert."""

    def send(self, message: str) -> str:
        return f"SLACK[URGENT]: {message}"


# --------------------
# Composition version
# --------------------


class Channel:
    """Base type for a delivery channel."""

    name = ""


class Priority:
    """Base type for a message priority."""

    label = ""


class EmailChannel(Channel):
    """Channel object responsible for email formatting."""

    name = "EMAIL"

    def format(self, priority: str, message: str) -> str:
        return f"{self.name}[{priority}]: {message}"


class SmsChannel(Channel):
    """Channel object responsible for SMS formatting."""

    name = "SMS"

    def format(self, priority: str, message: str) -> str:
        return f"{self.name}[{priority}]: {message}"


class SlackChannel(Channel):
    """Channel object responsible for Slack formatting."""

    name = "SLACK"

    def format(self, priority: str, message: str) -> str:
        return f"{self.name}[{priority}]: {message}"


class Normal(Priority):
    """Normal priority behavior."""

    label = "NORMAL"


class Urgent(Priority):
    """Urgent priority behavior."""

    label = "URGENT"


class Alert:
    """Composed alert that combines a channel and a priority."""

    def __init__(self, channel: Channel, priority: Priority) -> None:
        # Composition: Alert has a channel and has a priority.
        self.channel = channel
        self.priority = priority

    def send(self, message: str) -> str:
        """Build the final alert message."""
        channel_name = self.channel.name
        priority_label = self.priority.label
        return f"{channel_name}[{priority_label}]: {message}"


def run_checks() -> None:
    """Simple checks to prove both versions behave the same."""

    # Inheritance version checks.
    assert UrgentSmsAlert().send("Disk full") == "SMS[URGENT]: Disk full"
    assert EmailAlert().send("Weekly report") == "EMAIL[NORMAL]: Weekly report"

    # Composition version checks.
    assert (
        Alert(channel=SmsChannel(), priority=Urgent()).send("Disk full")
        == "SMS[URGENT]: Disk full"
    )
    assert (
        Alert(channel=EmailChannel(), priority=Normal()).send("Weekly report")
        == "EMAIL[NORMAL]: Weekly report"
    )
