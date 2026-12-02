# Normalizing Vendor Price Feeds

## Problem Description

Normalize vendor prices received in different data formats such as integers, floats, strings with commas and spaces, and None values.

Convert valid prices into Decimal with exactly two decimal places.

## Input Details

| Input Type         | Example    |
| ------------------ | ---------- |
| Integer            | 499        |
| Float              | 499.5      |
| String             | "1,299.00" |
| String with spaces | " 79 "     |
| None               | None       |

## Expected Output

```text
[
 Decimal('499.00'),
 Decimal('499.50'),
 Decimal('1299.00'),
 Decimal('79.00'),
 None
]
```

## Validation Rules

- Accept int, float, str and None.
- Remove extra spaces and commas from strings.
- Convert valid prices into Decimal.
- Format prices to two decimal places.
- Return None when the input is None.
- Raise TypeError for unsupported data types.

## Concepts Used

- Functions and Return Values
- Dynamic Typing
- Type Hints and Union Types
- isinstance() for Type Checking
- Decimal for Accurate Monetary Calculations
- String Methods (strip and replace)
- Exception Handling

## How to Run

```bash
uv run python main.py
```

## Learning Outcome

Learned to handle inconsistent external vendor data using type hints, runtime type checking and Decimal for accurate monetary calculations.
