"""Run the safe CSV upload sample."""

import tempfile
from pathlib import Path

from .upload import InvalidAmountError, parse_amount, process_csv

__all__ = ["InvalidAmountError", "main", "parse_amount", "process_csv"]


def main() -> None:
    """Process a small CSV where one row has a bad amount."""
    content = "id,amount\n1,100\n2,abc\n3,300\n"

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "payments.csv"
        path.write_text(content, encoding="utf-8")

        # The result reports good rows, bad rows and the good total.
        print(process_csv(path))


if __name__ == "__main__":
    main()
