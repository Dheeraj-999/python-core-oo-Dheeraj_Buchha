"""
Problem 3.4: Cinema Seat Availability Grid

A ticketing platform stores a seat map as a 2D list where 1 means booked
and 0 means free. It must list free seats and show how full each row is.

Nested comprehensions flatten the grid, while zip(*grid) transposes the rows
so column occupancy can be computed with the same one-line pattern.
"""

from __future__ import annotations


def free_seats(grid: list[list[int]]) -> list[str]:
    """Return seat labels (row letter plus seat number) for every free seat."""
    # Outer loop walks rows, inner loop walks seats; only zeros survive.
    return [
        f"{chr(ord('A') + row_index)}{seat_index + 1}"
        for row_index, row in enumerate(grid)
        for seat_index, seat in enumerate(row)
        if seat == 0
    ]


def row_occupancy(grid: list[list[int]]) -> list[float]:
    """Return the booked percentage for each row."""
    # One comprehension produces one percentage per row.
    return [round(sum(row) / len(row) * 100, 1) for row in grid]


def column_occupancy(grid: list[list[int]]) -> list[float]:
    """Return the booked percentage for each column."""
    # zip(*grid) transposes rows into columns without copying the grid.
    return [round(sum(column) / len(column) * 100, 1) for column in zip(*grid)]


if __name__ == "__main__":
    grid = [
        [1, 0, 1],
        [0, 0, 1],
        [1, 1, 0],
    ]

    print(f"free = {free_seats(grid)}")
    print(f"row_occupancy = {row_occupancy(grid)}")
    print(f"column_occupancy = {column_occupancy(grid)}")
