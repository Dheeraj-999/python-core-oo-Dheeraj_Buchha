# Flooring Cost Estimator for Mixed Room Shapes

## Problem Description

Create a `Shape` interface with `area()` and subclasses `Rectangle`, `Circle`
and `Triangle`. Write `estimate_cost(shapes, rate_per_sqm)` that totals any
collection of shapes without checking their types.

## Industry Scenario

An interior-design firm estimates tiling cost for rectangular rooms, round
alcoves and triangular corner nooks. The estimating code must keep working when
a new room shape is added.

## Design

- Every shape exposes the same `area()` method.
- `estimate_cost()` calls `area()` and never uses `isinstance()`.
- New shapes can join the list without touching the estimator.
- The demo rounds values only for display; the cost uses the exact total area.

## Sample Input

```python
shapes = [Rectangle(5, 4), Circle(2), Triangle(base=6, height=3)]
estimate_cost(shapes, rate_per_sqm=50)
```

## Sample Output

```text
areas = [20.0, 12.57, 9.0]
total_area = 41.57
cost = 2078.32
```

## Concepts Used

- Method overriding
- Programming to a common interface
- Polymorphic collections
- Open-closed principle

## How to Run

```bash
cd t09-Polymorphism/t09-p01-flooring-cost-estimator
uv run flooring-estimate
```

## Learning Outcome

Learned to write code against a shared interface so new shapes plug in without
changing the cost estimator.
