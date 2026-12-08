"""Run the mixed-shape flooring estimate sample."""

from .shapes import Circle, Rectangle, Triangle, estimate_cost

__all__ = ["Circle", "Rectangle", "Triangle", "estimate_cost", "main"]


def main() -> None:
    """Print areas, total area and estimated cost."""
    shapes = [Rectangle(5, 4), Circle(2), Triangle(base=6, height=3)]

    # Round only for display; the cost uses the exact total area.
    areas = [round(shape.area(), 2) for shape in shapes]
    total_area = sum(shape.area() for shape in shapes)
    cost = estimate_cost(shapes, rate_per_sqm=50)

    print(f"areas = {areas}")
    print(f"total_area = {round(total_area, 2)}")
    print(f"cost = {round(cost, 2)}")


if __name__ == "__main__":
    main()
