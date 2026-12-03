"""Multi-channel alert dispatch package."""

from .dispatch import notify


def main() -> None:
    """Run the alert dispatch example."""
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


__all__ = ["main", "notify"]
