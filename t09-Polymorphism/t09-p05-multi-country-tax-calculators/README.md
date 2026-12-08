# Multi-Country Tax Calculators

## Problem Description

Create `TaxPolicy` implementations and a `@register("IN")` registry decorator.
Write `tax_for(region, amount: Money) -> Money` using the `Money` value object
from problem 7.5. Unknown regions raise `UnknownRegionError`.

## Industry Scenario

A global SaaS company charges GST in India, VAT in the UAE and state sales tax
in California. A new country is added every few months, so regions must plug in
without editing existing policies.

## Design

- Each region is a `TaxPolicy` subclass that only sets its rate.
- `@register("IN")` stores the class in one module-level registry.
- `tax_for()` looks up the region and delegates to the policy.
- Calculations reuse `Money` from topic 7, so currency travels with the amount.
- The tax is rounded to two decimal places with `ROUND_HALF_UP`.
- Unknown regions raise a clear domain error.

## Sample Input

```python
tax_for("IN", Money(Decimal("1000"), "INR"))
tax_for("AE", Money(Decimal("1000"), "AED"))
tax_for("US-CA", Money(Decimal("1000"), "USD"))
```

## Sample Output

```text
Money(180.00, 'INR')
Money(50.00, 'AED')
Money(72.50, 'USD')
```

The demo prints only the three supported regions. An unknown region raises:

```text
UnknownRegionError: Unknown region: FR. Use: AE, IN, US-CA
```

## Concepts Used

- Polymorphism with a registry
- Decorator-based registration
- Reusing a value object across topics
- Open-closed principle
- Domain-specific exceptions

## How to Run

```bash
cd t09-Polymorphism/t09-p05-multi-country-tax-calculators
uv run tax-demo
```

## Learning Outcome

Learned to add new regional behavior by registering a policy class, without
changing the lookup or calculation code.
