"""Immutable catalog records built with a frozen dataclass."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """One retail product.

    ``frozen=True`` makes instances immutable after construction, so a
    loaded catalog cannot be changed by accident.
    """

    sku: str
    name: str
    price: float
