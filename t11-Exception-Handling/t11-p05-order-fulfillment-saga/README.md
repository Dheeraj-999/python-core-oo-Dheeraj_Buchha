# Order Fulfillment with Rollback of Completed Steps

## Problem Description

Implement a saga runner. Each step has an action and a compensation. When a step
fails, run the compensations of the completed steps in reverse order and record a
log. Compensation failures are logged and do not stop the others.

## Industry Scenario

Fulfilling an order reserves stock, charges the card and creates a shipment. If
shipment creation fails, the customer must be refunded and the stock released.

## Design

- A step is a `(name, action)` pair, which keeps the workflow list easy to read.
- `Compensation` pairs an undo name with the function that performs it.
- `register_compensation()` links a step name to its undo action.
- `run_saga()` records `ok` or `FAILED` for each attempted step.
- On failure, `_rollback()` walks completed steps in reverse order.
- A failed compensation is logged as `FAILED` and the loop continues.
- The failed step itself is not compensated because it never completed.

## Sample Input

```python
steps = [
    ("reserve_stock", ok),
    ("charge_card", ok),
    ("create_shipment", fail),
]
run_saga(steps)
```

## Sample Output

```text
['reserve_stock:ok', 'charge_card:ok', 'create_shipment:FAILED',
 'refund:ok', 'release_stock:ok']
```

`refund` runs before `release_stock` because completed steps are undone in
reverse order.

## Concepts Used

- Compensating transactions (the saga pattern)
- Reverse-order rollback
- Best-effort clean-up that continues after a compensation failure
- Exception handling around remote steps
- Action logs for auditability

## How to Run

```bash
cd t11-Exception-Handling/t11-p05-order-fulfillment-saga
uv run saga-demo
```

## Learning Outcome

Learned to coordinate multi-step business operations and undo completed work
when a later step fails, which is the standard answer to failures across
microservices.
