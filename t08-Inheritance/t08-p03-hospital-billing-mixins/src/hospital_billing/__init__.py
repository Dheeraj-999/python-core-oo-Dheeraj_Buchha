"""Run the hospital billing mixin sample."""

from .models import AuditMixin, Base, Invoice, SoftDeleteMixin, TimestampMixin

__all__ = [
    "AuditMixin",
    "Base",
    "Invoice",
    "SoftDeleteMixin",
    "TimestampMixin",
    "main",
]


def main() -> None:
    """Save an invoice and show MRO plus save order."""
    invoice = Invoice(invoice_id=77)
    invoice.save()

    print([cls.__name__ for cls in Invoice.__mro__])
    print(invoice.log)


if __name__ == "__main__":
    main()
