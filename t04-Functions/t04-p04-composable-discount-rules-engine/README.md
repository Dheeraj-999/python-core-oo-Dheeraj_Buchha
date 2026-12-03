# Composable Discount Rules Engine

## Problem Description

Build reusable discount rules and apply them to a price in order, without
adding a new conditional branch for each marketing campaign.

## Industry Scenario

Marketing campaigns change frequently. Closure-based rules let engineers
compose new combinations while keeping each discount rule independently
testable.

## Functions

```python
percent_off(pct)
flat_off(amount)
min_price(floor)
apply_discounts(price, rules)
```

Each factory returns a function that accepts a price and returns the adjusted
price. `apply_discounts` applies each callable from left to right.

## Sample Input

```python
apply_discounts(2000.0, [percent_off(10), flat_off(100), min_price(500)])
apply_discounts(550.0, [percent_off(10), flat_off(100), min_price(500)])
```

## Sample Output

```text
1700.0
500.0
```

## Algorithm

1. Create a closure for each configured discount or minimum price.
2. Start with the original price.
3. Pass the current price through each rule in order.
4. Return the final price.

Percentage discounts must be from 0 to 100. Flat discounts and minimum prices
must be non-negative. Input prices must be finite and non-negative.

## Concepts Used

- Functions as first-class values
- Closures that capture rule parameters
- `Callable` types
- Ordered function composition
- Input validation

## How to Run

```bash
uv run composable-discount-rules-engine
```

## Learning Outcome

Learned to replace changing conditional logic with small composable
functions.
