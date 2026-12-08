# Shopping Cart with Shared Tax Configuration

## Problem Description

Create a `Cart` with a class attribute `TAX_RATE = 0.18`, an instance list of
items, `add_item(name, price, qty)`, a `from_items(items)` classmethod factory,
a `format_money(value)` staticmethod, and computed `subtotal`, `tax` and
`total` properties.

## Industry Scenario

A retailer applies one GST rate to every cart. When the government changes the
rate, it must be possible to update every cart from one place.

## Design

- `TAX_RATE` is a class attribute, so every cart shares the same rate.
- `items` belongs to each instance, so carts keep independent contents.
- `Cart.from_items()` is a classmethod factory that constructs a populated cart.
- `Cart.format_money()` is a staticmethod because it does not need instance or
  class state.
- `subtotal`, `tax` and `total` are computed properties rather than duplicated
  stored fields.

## Sample Input

```python
cart = Cart.from_items([("Pen", 10, 5), ("Notebook", 50, 2)])
print(cart.subtotal, cart.tax, cart.total)
```

## Sample Output

```text
150 27.0 177.0
```

`Cart.format_money(cart.total)` returns `177.00`.

## Concepts Used

- Class attributes versus instance attributes
- `@classmethod` factory methods
- `@staticmethod` utility methods
- Computed properties
- Validating item data before it enters the cart

## How to Run

```bash
uv run shopping-cart
```

## Learning Outcome

Learned to place shared configuration on the class while keeping per-object
state on each instance, and to expose derived values as properties.
