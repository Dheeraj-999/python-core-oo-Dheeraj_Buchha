"""CSV upload processing that keeps going after bad rows."""

import csv
from pathlib import Path


class InvalidAmountError(Exception):
    """Raised when a row's amount is not a whole number."""


def parse_amount(text: str) -> int:
    """Convert a text amount, raising a domain error on bad input."""
    try:
        return int(text)
    except ValueError as exc:
        # Chain the low-level error so the original cause stays available.
        raise InvalidAmountError(f"invalid amount: {text}") from exc


def process_csv(path: Path) -> dict[str, object]:
    """Process a CSV file and always remove the upload lock.

    The ``with`` block guarantees the file is closed. The ``finally`` block
    guarantees the lock is removed even when something unexpected fails.
    """
    lock_path = path.with_suffix(".lock")
    lock_path.touch()

    processed = 0
    failed: list[tuple[int, str]] = []
    total = 0

    try:
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.reader(handle)
            next(reader, None)  # Skip the header row.
            # Line 1 is the header, so the first data row is line 2.
            for line_number, row in enumerate(reader, start=2):
                try:
                    if len(row) != 2:
                        raise InvalidAmountError(f"invalid row: {','.join(row)}")
                    amount = parse_amount(row[1])
                except InvalidAmountError as error:
                    # Record the row failure and continue with the next row.
                    failed.append((line_number, str(error)))
                    continue
                processed += 1
                total += amount
    finally:
        # Clean-up runs whether processing succeeded or raised.
        lock_path.unlink(missing_ok=True)

    return {"processed": processed, "failed": failed, "total": total}
