# Airline Dynamic Pricing Strategies

## Problem Description

Implement a `PricingStrategy` interface and the strategies `LastMinute`,
`EarlyBird` and `Loyalty`. `price(base, context, strategies)` applies the
applicable strategies in order.

## Industry Scenario

An airline adjusts fares with last-minute surcharges, early-bird discounts,
festival markups and loyalty discounts. Business teams add or retire rules every
month, so the pricing workflow must stay stable.

## Rules

- `LastMinute` adds 40 percent when departure is within 7 days.
- `EarlyBird` removes 15 percent when departure is more than 60 days away.
- `Loyalty` removes 5 percent for Gold tier travellers.
- Strategies that do not apply return the price unchanged.

## Sample Input

```python
price(
    5000,
    context={"days_to_departure": 3, "tier": "Gold"},
    strategies=[EarlyBird(), LastMinute(), Loyalty()],
)
```

## Sample Output

```text
6650.0
```

Calculation: `5000 x 1.40 = 7000`, then `x 0.95 = 6650`. `EarlyBird` is skipped
because departure is only 3 days away.

## Concepts Used

- Strategy pattern
- Rule composition
- Polymorphic objects with one interface
- Open-closed principle

## How to Run

```bash
cd t09-Polymorphism/t09-p04-airline-dynamic-pricing
uv run pricing-demo
```

## Learning Outcome

Learned to model changing business rules as independent strategy objects that
can be added, removed or reordered without editing the pricing function.
