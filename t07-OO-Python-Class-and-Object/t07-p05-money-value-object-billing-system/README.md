# Money Value Object for a Billing System

## Problem Description

Implement an immutable `Money(amount: Decimal, currency: str)` value object
with `__add__`, `__sub__`, `__mul__` (by `int`), `__eq__`, `__lt__`,
`__hash__` and `__repr__`. Adding different currencies raises
`CurrencyMismatchError`.

## Industry Scenario

A billing platform lost money because amounts in different currencies were
added together as plain numbers. A `Money` type refuses invalid arithmetic.

## Design

- The class is a frozen dataclass, so `amount` and `currency` cannot be changed
  after construction.
- Arithmetic returns a new `Money` instead of mutating either operand.
- Adding, subtracting or ordering different currencies raises
  `CurrencyMismatchError`.
- Equality and hashing use both the amount and the currency, so `Money` values
  work correctly in sets and as dictionary keys.
- The amount must be a finite `Decimal`; binary floats are rejected to avoid
  rounding errors.

## Sample Input

```python
a = Money(Decimal("100.00"), "INR")
b = Money(Decimal("50.50"), "INR")
print(a + b)
print(a * 3)
print(sorted([a, b]))
Money(Decimal("1"), "USD") + a
```

## Sample Output

```text
Money(150.50, 'INR')
Money(300.00, 'INR')
[Money(50.50, 'INR'), Money(100.00, 'INR')]
CurrencyMismatchError: cannot add USD to INR
```

## Concepts Used

- Value objects and immutability
- Operator overloading
- The Python data model (`__add__`, `__eq__`, `__hash__`, `__lt__`)
- Currency-aware validation
- Safe use as set members and dictionary keys

## How to Run

```bash
uv run money-value
```

## Learning Outcome

Learned to model domain values with the data model so invalid operations fail
at the type boundary instead of silently corrupting billing calculations.
