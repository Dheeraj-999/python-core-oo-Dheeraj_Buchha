# Retail Product Catalog Records

## Problem Description

Create `@dataclass(frozen=True) Product(sku, name, price)`, sort a list of
products by price, and show that assigning to a field raises
`FrozenInstanceError`.

## Industry Scenario

A retail catalog service handles thousands of product records. Loaded records
must never be modified and must be sortable by price.

## Design

- `frozen=True` prevents any field from being reassigned.
- Sorting uses `sorted(items, key=lambda p: p.price)` without changing records.
- The demo catches `FrozenInstanceError` and prints the message.
- A frozen dataclass is a compact, safe data transfer object.

## Sample Input

```python
items = [
    Product("P3", "Mouse", 499),
    Product("P1", "Keyboard", 1299),
    Product("P2", "Cable", 99),
]
[p.name for p in sorted(items, key=lambda p: p.price)]
items[0].price = 1
```

## Sample Output

```text
['Cable', 'Mouse', 'Keyboard']
FrozenInstanceError: cannot assign to field 'price'
```

## Concepts Used

- Frozen dataclasses
- Immutable data transfer objects
- Sorting with a key function
- `FrozenInstanceError`

## How to Run

```bash
cd t10-Dataclasses/t10-p01-retail-product-catalog
uv run catalog-demo
```

## Learning Outcome

Learned to build immutable records with almost no boilerplate and trust that
loaded data cannot be changed in place.
