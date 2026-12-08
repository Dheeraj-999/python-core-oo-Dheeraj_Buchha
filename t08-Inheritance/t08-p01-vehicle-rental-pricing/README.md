# Vehicle Rental Pricing

## Problem Description

Create a base `Vehicle` class and extend it with `Car` and `Bike` rentals.
Cars include mandatory insurance, while bikes do not.

## Industry Scenario

A rental company prices cars and bikes differently. Cars need mandatory
insurance per day, but the rest of the rental calculation is shared.

## Solution

- `Vehicle` stores `name` and `daily_rate`.
- `rent_cost(days)` calculates the shared base cost.
- `Car` overrides `rent_cost()` and adds insurance using `super()`.
- `Bike` reuses the base method without extra charges.

## Sample Input

```python
Car("Swift").rent_cost(3)
Bike("Splendor").rent_cost(3)
```

## Sample Output

```text
6900
1500
```

## How to Run

```bash
cd t08-Inheritance/t08-p01-vehicle-rental-pricing
uv run vehicle-rental
```

## Learning Outcome

Learned basic inheritance and method overriding by extending shared vehicle
behavior for a special case.
