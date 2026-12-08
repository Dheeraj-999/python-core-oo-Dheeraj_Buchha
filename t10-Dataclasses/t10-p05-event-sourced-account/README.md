# Event-Sourced Account with Typed Events

## Problem Description

Create frozen, slotted, keyword-only dataclasses `Deposited` and `Withdrawn`.
Write `to_dict` and `from_dict` using a type registry, and `replay(events)` to
derive the balance. Unknown event types raise `UnknownEventError`.

## Industry Scenario

A bank stores every account change as an immutable event so auditors can replay
history. Events are serialized to JSON for the event store and rebuilt later.

## Design

- `frozen=True` keeps stored history immutable.
- `slots=True` keeps many events memory-efficient.
- `kw_only=True` makes serialized field order irrelevant when rebuilding.
- `to_dict()` adds a `type` tag before the dataclass fields.
- `from_dict()` looks up the class in a small registry.
- `replay()` folds events in order to derive the balance.
- Unknown type tags raise `UnknownEventError`.

## Sample Input

```python
events = [
    Deposited(account_id="A1", amount=500),
    Withdrawn(account_id="A1", amount=200),
]
print(replay(events))
print([to_dict(e) for e in events])
```

## Sample Output

```text
300
[{'type': 'Deposited', 'account_id': 'A1', 'amount': 500},
 {'type': 'Withdrawn', 'account_id': 'A1', 'amount': 200}]
```

## Concepts Used

- Frozen, slotted and keyword-only dataclasses
- `asdict` serialization
- Type registries
- Round-trip serialization
- Event sourcing and replay

## How to Run

```bash
cd t10-Dataclasses/t10-p05-event-sourced-account
uv run event-demo
```

## Learning Outcome

Learned to store state changes as immutable typed events and rebuild current
state by replaying them.
