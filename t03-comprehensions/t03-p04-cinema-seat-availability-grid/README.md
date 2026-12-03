# Cinema Seat Availability Grid

## Problem Description

A ticketing platform stores a seat map as a 2D list where `1` means booked and
`0` means free. List the free seats and show how full each row is. Use nested
comprehensions to flatten the grid and `zip(*grid)` for column occupancy.

## Industry Scenario

Seat maps, spreadsheets and image grids are all 2D structures. Flattening and
aggregating them with comprehensions avoids hand-written nested loops and is
easy to test.

## Algorithm

1. Walk rows with `enumerate` to get the row letter index.
2. Walk seats with `enumerate` to get the seat number.
3. Keep coordinates where the seat value is `0`.
4. Format each free seat as a row letter plus seat number.
5. Compute row occupancy from each row's sum.
6. Use `zip(*grid)` to transpose rows into columns for column occupancy.

## Sample Input

```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0],
]
```

## Sample Output

```text
free = ['A2', 'B1', 'B2', 'C3']
row_occupancy = [66.7, 33.3, 66.7]
column_occupancy = [66.7, 33.3, 66.7]
```

## Why Comprehensions?

The output is one list of labels and two lists of percentages. Comprehensions
express "one output per input" directly, and nesting them mirrors the two
dimensions of the seat grid without mutating it.

## Concepts Used

- Nested list comprehensions
- Flattening a 2D list
- `enumerate` for indexes and labels
- `zip(*grid)` for transposition
- Percentage aggregation and rounding

## How to Run

```bash
uv run python -m cinema_seats.seat_map
```

## Learning Outcome

Learned nested comprehensions and 2D data handling, including a simple
transpose with `zip(*grid)`.
