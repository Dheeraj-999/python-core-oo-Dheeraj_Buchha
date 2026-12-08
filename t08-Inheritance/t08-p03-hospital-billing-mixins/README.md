# Audit, Timestamp and Soft-Delete Mixins for Hospital Billing

## Problem Description

Build cooperative mixins that add audit, timestamp, and soft-delete behavior to
an invoice model. Print the method resolution order and the save log.

## Industry Scenario

Compliance requires every hospital invoice to be timestamped, audited on save,
and soft-deleted instead of permanently removed.

## Solution

- `Base` provides shared state and the final `save()` step.
- Each mixin adds one behavior and calls `super().save()`.
- `Invoice` combines the mixins using multiple inheritance.
- The MRO controls the order of cooperative `super()` calls.

## Sample Input

```python
inv = Invoice(invoice_id=77)
inv.save()
print([c.__name__ for c in Invoice.__mro__])
print(inv.log)
```

## Sample Output

```text
['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']
['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
```

## How to Run

```bash
cd t08-Inheritance/t08-p03-hospital-billing-mixins
uv run billing-mixins
```

## Learning Outcome

Learned how cooperative mixins and Python's MRO work together to compose
reusable behaviors safely.
