"""Room shapes and a cost estimator that depends only on the shape interface."""

from math import pi


class Shape:
    """Common interface for every room shape."""

    def area(self) -> float:
        """Return the area in square metres."""
        raise NotImplementedError("Shapes must implement area()")


class Rectangle(Shape):
    """Rectangular room."""

    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        # Rectangle area is width times height.
        return float(self.width * self.height)


class Circle(Shape):
    """Round alcove."""

    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        # Circle area is pi times radius squared.
        return pi * self.radius**2


class Triangle(Shape):
    """Triangular corner nook."""

    def __init__(self, base: float, height: float) -> None:
        self.base = base
        self.height = height

    def area(self) -> float:
        # Triangle area is half of base times height.
        return 0.5 * self.base * self.height


def estimate_cost(shapes: list[Shape], rate_per_sqm: float) -> float:
    """Total the areas of any shapes and multiply by the rate.

    This function never checks an object's type. It only relies on the
    shared ``area()`` method, so new shapes work without changing it.
    """
    total_area = sum(shape.area() for shape in shapes)
    return total_area * rate_per_sqm
