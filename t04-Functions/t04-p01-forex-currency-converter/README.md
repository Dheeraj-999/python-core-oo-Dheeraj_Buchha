# Forex Currency Converter

## Problem Description

Convert an amount from one currency to another using a configurable rate
table. Apply an optional payment-partner fee and round the result to two
decimal places.

## Industry Scenario

A travel-booking site displays prices in the traveller's currency. The
payment partner charges an optional fee on the converted amount.

## Function Signature

```python
convert(amount, from_cur="USD", to_cur="INR", rates=None, *, fee_pct=0.0)
```

`rates` maps currency codes to their value relative to USD. The default table
uses `USD = 1.0` and `INR = 83.0`. `fee_pct` is keyword-only and is added to
the converted amount as a service charge.

## Sample Input

```python
convert(100)
convert(100, fee_pct=1.5)
```

## Sample Output

```text
8300.00
8424.50
```

The supplied prompt's second sample (8175.50) subtracts 1.5%, which conflicts
with its description of a fee being charged. This implementation follows the
scenario and adds the fee.

## Algorithm

1. Look up both currencies in the supplied or default rate table.
2. Convert through the USD base rate.
3. Add the percentage service fee when provided.
4. Return the result rounded to two decimal places.

## Concepts Used

- Default argument values
- Keyword-only parameters
- Mapping-based configuration
- Input validation and `ValueError`
- Rounded monetary results

## How to Run

```bash
uv run python -m forex_currency_converter.converter
```

## Learning Outcome

Learned to make function calls clear and hard to misuse with defaults and
keyword-only options.
