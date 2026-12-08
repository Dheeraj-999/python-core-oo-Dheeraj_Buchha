# Parking Lot Management

## Problem Description

Create `ParkingLot(capacity)` with `park(plate) -> ticket_id`,
`leave(ticket_id, hours) -> fee`, and a read-only `available_slots` property.
A full lot raises `LotFullError`, an unknown ticket raises
`InvalidTicketError`, and ticket IDs increase from `1`.

## Industry Scenario

A mall parking system issues tickets, tracks free slots, and charges Rs. 30 per
hour when a car leaves.

## Design

- Capacity and active tickets are private instance state.
- `available_slots` is a read-only computed property, so callers cannot set it
  directly to an impossible value.
- `park()` increments the ticket sequence only after a slot is available.
- `leave()` validates the ticket before calculating the fee and removing it.
- Custom exceptions express domain failures clearly:
  `LotFullError` and `InvalidTicketError` both inherit from `ParkingError`.

## Sample Input

```python
lot = ParkingLot(2)
print(lot.park("TN01AB1234"))
print(lot.park("TN02CD5678"))
print(lot.park("TN03EF9999"))
print(lot.leave(1, hours=3))
print(lot.available_slots)
```

## Sample Output

```text
1
2
LotFullError: No free slots
90
1
```

The demo catches `LotFullError` and prints the exception name and message.

## Concepts Used

- Stateful object design
- Encapsulated capacity invariants
- Read-only properties
- Custom exception hierarchies
- Sequential identifier generation
- Domain fee calculation

## How to Run

```bash
uv run parking-lot
```

## Learning Outcome

Learned to protect object invariants by changing state only through methods,
and to represent domain failures with dedicated exception types.
