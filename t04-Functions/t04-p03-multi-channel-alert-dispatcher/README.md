# Multi-Channel Alert Dispatcher

## Problem Description

Create one dispatch record for each recipient of an alert, preserving the
channel, message, priority and any extra metadata.

## Industry Scenario

An operations team sends the same alert to multiple on-call engineers through
different channels, sometimes with metadata such as region or ticket ID.

## Function Signature

```python
notify(channel, message, *recipients, priority="normal", **metadata) -> list[dict]
```

The function returns an independent record per recipient. Extra metadata is
copied into each record; field names reserved for the dispatch record cannot
be reused as metadata.

## Sample Input

```python
notify(
    "sms",
    "Server down",
    "ops1",
    "ops2",
    priority="high",
    region="south",
)
```

## Sample Output

```python
[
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
```

## Algorithm

1. Collect each recipient from `*recipients`.
2. Build a new record for every recipient.
3. Add a shallow copy of the extra `**metadata` to each record.
4. Return the list of dispatch records.

## Concepts Used

- Variadic positional parameters (`*args`)
- Keyword-only parameters
- Variadic keyword parameters (`**kwargs`)
- Typed list and dictionary return values

## How to Run

```bash
uv run python -m multi_channel_alert_dispatcher.dispatch
```

## Learning Outcome

Learned to use variadic arguments to keep an internal notification API
flexible without losing a consistent result shape.
