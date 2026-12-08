# Topic 10 — Dataclasses

## Focus

Concise data-holding classes with defaults, validation, immutability,
serialization and ordering, using the `dataclasses` module.

## Problems

| # | Problem | Dataclass Focus | Difficulty |
| - | ------- | --------------- | ---------- |
| 10.1 | [Retail Product Catalog Records](t10-p01-retail-product-catalog/) | Frozen immutable records | Easy |
| 10.2 | [Patient Record with Safe Defaults](t10-p02-patient-record-safe-defaults/) | Mutable defaults and `default_factory` | Easy |
| 10.3 | [Order with Validated Line Items](t10-p03-order-validated-line-items/) | `__post_init__` validation and properties | Intermediate |
| 10.4 | [Application Configuration Loader](t10-p04-application-config-loader/) | `fields`, `asdict` and `replace` | Intermediate |
| 10.5 | [Event-Sourced Account with Typed Events](t10-p05-event-sourced-account/) | Frozen, slots, kw_only and serialization | Hard |

## Dataclass Features

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Prevent accidental edits | `frozen=True` | `Product` records |
| Safely default to a list | `field(default_factory=list)` | Patient allergies |
| Reject invalid objects | `__post_init__` | Positive order quantity |
| Derive a value | Property | `Order.total` |
| Discover accepted keys | `fields()` | Config loading |
| Convert to a dictionary | `asdict()` | JSON serialization |
| Copy with changes | `replace()` | Debug config copy |
| Save memory per record | `slots=True` | Bank events |
| Force named arguments | `kw_only=True` | Bank events |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t10-Dataclasses/t10-p01-retail-product-catalog
uv run catalog-demo
```

## Learning Outcomes

- Replace boilerplate data classes with `@dataclass`.
- Use frozen instances for safe, immutable records.
- Avoid shared mutable defaults with `default_factory`.
- Validate data before invalid objects can exist.
- Serialize, reload and copy configuration safely.
- Model immutable domain events that round-trip through JSON.
