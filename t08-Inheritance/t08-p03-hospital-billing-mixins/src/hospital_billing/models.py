"""Cooperative mixins for a simple hospital billing model."""

from datetime import UTC, datetime


class Base:
    """Base model that performs the final save step."""

    def __init__(self) -> None:
        self.log: list[str] = []
        self.saved_at: str | None = None
        self.is_deleted = False

    def save(self) -> None:
        # This is the final step in the cooperative chain.
        self.log.append("base:persisted")


class TimestampMixin(Base):
    """Mixin that records when the model was saved."""

    def save(self) -> None:
        # Cooperative mixins call super() so the next class in MRO runs.
        self.saved_at = datetime.now(UTC).isoformat()
        self.log.append("timestamp:set")
        super().save()


class AuditMixin(Base):
    """Mixin that records an audit event before saving."""

    def save(self) -> None:
        self.log.append("audit:begin")
        super().save()


class SoftDeleteMixin(Base):
    """Mixin that blocks saving deleted records."""

    def save(self) -> None:
        if self.is_deleted:
            raise ValueError("Cannot save a deleted record")

        self.log.append("softdelete:check")
        super().save()


class Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base):
    """Hospital invoice model composed from reusable mixins."""

    def __init__(self, invoice_id: int) -> None:
        super().__init__()
        self.invoice_id = invoice_id

    def delete(self) -> None:
        """Mark the invoice as deleted instead of removing it."""
        self.is_deleted = True
