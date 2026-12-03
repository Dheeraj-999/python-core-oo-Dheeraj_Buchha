# Delivery Route Waypoints with Tuples

## Problem Description

A food-delivery app stores each stop as a latitude and longitude pair that must
not be changed accidentally by other code. Unpack the start and end points,
compute the bounding box, and show that modifying a tuple raises `TypeError`.

## Industry Scenario

Coordinates are domain values: once a stop is recorded, its position must stay
stable. Tuples make that guarantee at the language level, which prevents a
whole class of accidental-mutation bugs in routing code.

## Algorithm

1. Read the first tuple as the start point and the last tuple as the end point.
2. Unpack every waypoint into `lat` and `lon` values.
3. Compute `min_lat`, `max_lat`, `min_lon` and `max_lon`.
4. Return the bounding box as `(min_lat, max_lat, min_lon, max_lon)`.
5. Attempt `point[0] = 0.0` to demonstrate immutability.

## Sample Input

```python
[(13.08, 80.27), (13.00, 80.20), (12.97, 80.22)]
```

## Sample Output

```text
start = (13.08, 80.27)
end = (12.97, 80.22)
bounding_box = (12.97, 13.08, 80.2, 80.27)
immutability_error = 'tuple' object does not support item assignment
```

## Why a Tuple?

A tuple is ordered and immutable. It communicates "this pair is a value, not a
record to edit", uses less memory than a list, and can be used as a dictionary
key or set element. Use a list instead when stops need to be added or removed.

## Concepts Used

- Tuples and immutability
- Tuple unpacking
- Iteration over coordinate pairs
- Bounding box calculation
- `TypeError` for immutable objects

## How to Run

```bash
uv run python -m delivery_route_waypoints.waypoints
```

## Learning Outcome

Learned to use tuples for safe domain values and to unpack coordinate data
clearly, while relying on the interpreter to reject accidental mutation.
