# Order with Validated Line Items

## Problem Description

Create `LineItem(sku, qty, unit_price)` and `Order(order_id, items)`
dataclasses. `__post_init__` validates that quantity is positive and price is
not negative. `Order.total` is a computed property.

## Industry Scenario

An order service must reject impossible data, such as zero quantities, before it
reaches the payment system.

## Design

- `LineItem.__post_init__` validates every line at construction time.
- Invalid line items raise `ValueError` with the offending SKU.
- `Order.total` is derived from the line items instead of stored separately.
- Because validation happens in `__post_init__`, an invalid object cannot exist.

## Sample Input

```python
Order("O1", [LineItem("P1", 2, 499.0), LineItem("P2", 1, 150.0)]).total
Order("O2", [LineItem("P2", 0, 150.0)])
```

## Sample Output

```text
1148.0
ValueError: qty must be positive for sku P2
```

## Concepts Used

- `__post_init__` validation
- Computed properties
- Dataclasses with domain rules
- Failing fast before downstream systems

## How to Run

```bash
cd t10-Dataclasses/t10-p03-order-validated-line-items
uv run order-demo
```

## Learning Outcome

Learned to enforce invariants inside `__post_init__` so invalid records are
rejected at the boundary.
