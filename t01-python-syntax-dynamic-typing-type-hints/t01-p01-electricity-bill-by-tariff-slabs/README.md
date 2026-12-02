# Electricity Bill by Tariff Slabs

## Problem Description

Calculate a household's electricity bill based on the number of units consumed using a slab-based tariff system.

## Tariff Details

| Units Consumed  |              Rate |
| --------------- | ----------------: |
| First 100 units |              Free |
| Next 100 units  | Rs. 2.50 per unit |
| Above 200 units | Rs. 4.00 per unit |

Fixed monthly charge: Rs. 50

## Sample Input

```text
Units consumed: 250
```

## Sample Output

```text
Units: 250
Energy charge: 450.00
Fixed charge: 50.00
Total payable: 500.00
```

## Concepts Used

- Variables and Data Types
- User Input and Type Conversion
- Arithmetic Operators
- Conditional Statements (if, elif, else)
- F-Strings for Formatted Output
- Input Validation

## How to Run

```bash
uv run python src/electricity_bill/main.py
```

## Learning Outcome

Learned to implement slab-based pricing logic using conditional statements and display a formatted electricity bill using Python f-strings.
