# E-Commerce Toolkit Package Layout

## Problem Description

Split shared e-commerce functionality into a package with `pricing` and
`inventory` subpackages. Expose `calculate_total` from the top-level `ecom`
package and use relative imports within the package.

## Industry Scenario

An e-commerce platform's shared library has grown into a large single file.
Smaller modules provide clear ownership and a stable public API.

## Package Layout

```text
ecom/
├── __init__.py
├── pricing/
│   ├── __init__.py
│   ├── tax.py
│   └── discount.py
└── inventory/
    ├── __init__.py
    └── stock.py
```

`calculate_total(items, gst_rate=0.18)` sums item prices and adds GST.
Pricing also provides GST and percentage-discount helpers; inventory exposes
a stock-availability helper.

## Sample Input

```text
python -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
python -c "from ecom.pricing.tax import gst; print(gst(1000))"
```

## Sample Output

```text
1180.0
180.0
```

## Concepts Used

- Packages and subpackages
- `__init__.py` public API exports
- Relative imports between package modules
- Separating pricing from inventory

## How to Run

```bash
uv run --directory t05-p03-ecommerce-toolkit python -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
```

## Learning Outcome

Learned to divide a growing library into cohesive subpackages while exposing
a concise top-level API for common use.
