# Type-Safe Courier Rate Calculator

## Problem Description

Calculate courier shipping charges based on service type, package weight, delivery zone and insurance selection.

## Rate Details

| Service Type | Base Charge | Per Kg Charge |
| ------------ | ----------: | ------------: |
| Standard     |      Rs. 40 |        Rs. 12 |
| Express      |      Rs. 90 |        Rs. 20 |

Additional Charges:

- National delivery: 1.5 times the calculated shipping cost.
- Insurance: Additional 2% charge.
- Local delivery: No additional zone multiplier.

## Sample Input

```python
ship_cost("express", 2.5, "national", insured=True)
```

## Sample Output

```text
Decimal('214.20')
```

## Validation Rules

- Accept only standard and express services.
- Accept only local and national delivery zones.
- Reject negative package weight.
- Apply insurance charge only when selected.
- Return the final cost as Decimal.

## Concepts Used

- Functions and Return Values
- Type Hints
- Literal Types
- Decimal for Accurate Monetary Calculations
- Conditional Statements
- Default Function Parameters
- Static Type Checking using mypy

## How to Run

```bash
uv run python main.py
```

## Type Checking

```bash
uv run mypy main.py
```

## Learning Outcome

Learned to build a type-safe courier pricing system using Literal type hints, Decimal calculations and mypy to identify invalid arguments before execution.
