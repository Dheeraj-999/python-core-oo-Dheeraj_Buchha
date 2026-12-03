# In-Stock Product Listing

## Problem Description

An e-commerce storefront must show only products that are in stock, with
names in upper case on the banner. Use a list comprehension to return the
upper-cased names of products whose stock is greater than zero.

## Industry Scenario

Product listing pages constantly filter and transform catalogue records.
Doing both in one comprehension keeps the presentation logic short and keeps
the source records untouched.

## Algorithm

1. Walk each product record in the catalogue.
2. Keep only records where `stock > 0`.
3. Transform the surviving names with `.upper()`.
4. Return the resulting list.

## Sample Input

```python
[
    {'name': 'Laptop', 'stock': 5},
    {'name': 'Mouse', 'stock': 12},
    {'name': 'Webcam', 'stock': 0},
]
```

## Sample Output

```text
['LAPTOP', 'MOUSE']
```

## Why a List Comprehension?

A list comprehension is ideal when the result is a small list that will be
iterated more than once or displayed. It combines `filter` and `map` into one
readable expression and avoids building intermediate lists.

## Concepts Used

- List comprehensions
- Filtering with an `if` clause
- Transforming values in the output expression
- Typed dictionaries for record shape
- `str.upper()` for presentation

## How to Run

```bash
uv run python -m in_stock_products.listing
```

## Learning Outcome

Learned to filter and transform records the Pythonic way with a single list
comprehension.
