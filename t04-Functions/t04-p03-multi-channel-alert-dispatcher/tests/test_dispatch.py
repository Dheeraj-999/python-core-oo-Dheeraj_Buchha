import pytest
from multi_channel_alert_dispatcher import notify


def test_notify_builds_a_record_per_recipient() -> None:
    records = notify(
        "sms",
        "Server down",
        "ops1",
        "ops2",
        priority="high",
        region="south",
    )

    assert records == [
        {
            "channel": "sms",
            "to": "ops1",
            "msg": "Server down",
            "priority": "high",
            "region": "south",
        },
        {
            "channel": "sms",
            "to": "ops2",
            "msg": "Server down",
            "priority": "high",
            "region": "south",
        },
    ]
    records[0]["region"] = "north"
    assert records[1]["region"] == "south"


def test_notify_without_recipients_returns_empty_list() -> None:
    assert notify("email", "Maintenance") == []


def test_notify_prevents_metadata_from_overwriting_record_fields() -> None:
    with pytest.raises(ValueError, match="dispatch fields"):
        notify("sms", "Server down", "ops1", to="attacker")
