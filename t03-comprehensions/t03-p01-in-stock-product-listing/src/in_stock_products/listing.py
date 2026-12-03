"""
Problem 3.1: In-Stock Product Listing

An e-commerce storefront must show only products that are in stock, with
names in upper case on the banner.

A list comprehension expresses the filter and the transform in one readable
expression. The result is a small list that the caller can reuse.
"""

from __future__ import annotations

from typing import TypedDict


class Product(TypedDict):
    """A product record from the storefront catalogue."""

    name: str
    stock: int


def in_stock_names(products: list[Product]) -> list[str]:
    """Return upper-cased names of products whose stock is greater than zero."""
    # Read left to right: take each product, keep stock > 0, then upper-case its name.
    return [product["name"].upper() for product in products if product["stock"] > 0]


if __name__ == "__main__":
    products: list[Product] = [
        {"name": "Laptop", "stock": 5},
        {"name": "Mouse", "stock": 12},
        {"name": "Webcam", "stock": 0},
    ]

    print(in_stock_names(products))
