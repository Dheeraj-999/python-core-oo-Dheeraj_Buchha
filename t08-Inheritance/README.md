# Topic 8 — Inheritance

## Focus

Reusing and specializing behavior with `super()`, multi-level hierarchies,
cooperative mixins, method resolution order, the Template Method pattern, and
knowing when composition is the better choice.

## Problems

| # | Problem | Inheritance Focus | Difficulty |
| - | ------- | ----------------- | ---------- |
| 8.1 | [Vehicle Rental Pricing](t08-p01-vehicle-rental-pricing/) | Basic inheritance and method overriding | Easy |
| 8.2 | [Payroll for Engineers and Managers](t08-p02-payroll-engineers-managers/) | `super()` and extending parent behavior | Intermediate |
| 8.3 | [Audit, Timestamp and Soft-Delete Mixins](t08-p03-hospital-billing-mixins/) | Cooperative mixins and the MRO | Hard |
| 8.4 | [Escaping Class Explosion: Alerts via Composition](t08-p04-alerts-composition-refactor/) | Composition over inheritance | Hard |
| 8.5 | [Insurance Premium Engine with Template Method](t08-p05-insurance-premium-template-method/) | Template Method pattern | Hard |

## Inheritance Patterns

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Share common setup | Base class | `Vehicle` name and daily rate |
| Specialize one step | Method overriding | `Car.rent_cost()` adds insurance |
| Extend parent logic | `super()` | Engineer bonus and manager allowance |
| Compose reusable behavior | Cooperative mixins | Audit, timestamp and soft-delete |
| Understand call order | Method resolution order | `Invoice.__mro__` |
| Avoid class explosion | Composition | `Alert(channel, priority)` |
| Fix a workflow, vary the steps | Template Method | `Policy.premium()` |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t08-Inheritance/t08-p01-vehicle-rental-pricing
uv run vehicle-rental
```

## Learning Outcomes

- Reuse shared state and behavior through a base class.
- Extend parent methods with `super()` instead of duplicating logic.
- Build cooperative mixins that pass control along the MRO.
- Read a class's method resolution order to predict which method runs.
- Refactor inheritance explosions into composable parts.
- Keep a workflow fixed with the Template Method pattern while products vary.
