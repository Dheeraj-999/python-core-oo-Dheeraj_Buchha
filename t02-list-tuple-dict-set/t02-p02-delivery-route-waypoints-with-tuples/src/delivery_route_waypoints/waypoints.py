"""
Problem 2.2: Delivery Route Waypoints with Tuples

Store delivery stops as (latitude, longitude) tuples.
Tuples are immutable, so a coordinate cannot be changed accidentally by
another part of the code - a useful safety property for domain values.

Return the start point, the end point and the bounding box:
(min_lat, max_lat, min_lon, max_lon).
"""

from __future__ import annotations

# Type aliases document the shape of the domain data clearly.
Coordinate = tuple[float, float]
BoundingBox = tuple[float, float, float, float]


def analyze_waypoints(
    waypoints: list[Coordinate],
) -> dict[str, Coordinate | BoundingBox]:
    """Return start, end and bounding box for route waypoints."""
    if not waypoints:
        raise ValueError("Waypoints cannot be empty")

    # Tuple unpacking keeps the first and last stops readable.
    start = waypoints[0]
    end = waypoints[-1]

    # Pull latitudes and longitudes into separate sequences so min/max are easy.
    lats = [lat for lat, _ in waypoints]
    lons = [lon for _, lon in waypoints]

    # The bounding box is itself a tuple: it is a derived value, not a mutable record.
    bounding_box: BoundingBox = (min(lats), max(lats), min(lons), max(lons))

    return {"start": start, "end": end, "bounding_box": bounding_box}


def show_tuple_immutability(point: Coordinate) -> str:
    """Demonstrate that tuples cannot be modified."""
    try:
        point[0] = 0.0  # type: ignore[index]
    except TypeError as error:
        # A TypeError proves the coordinate is protected from accidental writes.
        return str(error)
    return "Tuple was modified"


if __name__ == "__main__":
    waypoints = [(13.08, 80.27), (13.00, 80.20), (12.97, 80.22)]
    result = analyze_waypoints(waypoints)

    print(f"start = {result['start']}")
    print(f"end = {result['end']}")
    print(f"bounding_box = {result['bounding_box']}")
    print(f"immutability_error = {show_tuple_immutability(waypoints[0])}")
