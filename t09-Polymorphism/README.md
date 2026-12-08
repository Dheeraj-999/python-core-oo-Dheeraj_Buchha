# Topic 9 — Polymorphism

## Focus

One interface, many behaviors, through method overriding, duck typing, abstract
base classes, factories, strategy objects and registry-based dispatch.

## Problems

| # | Problem | Polymorphism Focus | Difficulty |
| - | ------- | ------------------ | ---------- |
| 9.1 | [Flooring Cost Estimator for Mixed Room Shapes](t09-p01-flooring-cost-estimator/) | Method overriding and a common interface | Easy |
| 9.2 | [Checkout with Card, UPI and Wallet](t09-p02-checkout-payment-methods/) | Duck typing and the open-closed principle | Intermediate |
| 9.3 | [Report Exporters Using ABC and a Factory](t09-p03-report-exporters-abc-factory/) | Abstract base classes and factories | Hard |
| 9.4 | [Airline Dynamic Pricing Strategies](t09-p04-airline-dynamic-pricing/) | Strategy pattern and rule composition | Hard |
| 9.5 | [Multi-Country Tax Calculators](t09-p05-multi-country-tax-calculators/) | Polymorphism with a registry | Hard |

## Polymorphism Patterns

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Treat different types the same way | Shared method interface | `Shape.area()` |
| Accept any object that fits | Duck typing | `checkout(methods, amount)` |
| Enforce an interface | Abstract base class | `Exporter.export()` |
| Choose an implementation | Factory | `get_exporter("csv")` |
| Swap business rules | Strategy objects | `price(base, context, strategies)` |
| Add behavior without edits | Registry decorator | `@register("IN")` |
| Reuse a domain value | Package dependency | `Money` from topic 7 |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t09-Polymorphism/t09-p01-flooring-cost-estimator
uv run flooring-estimate
```

## Learning Outcomes

- Depend on a shared method instead of concrete classes.
- Use duck typing where a formal interface is unnecessary.
- Enforce contracts with abstract base classes.
- Select implementations through a small factory.
- Compose changing rules with strategy objects.
- Register new behavior without modifying existing code.
