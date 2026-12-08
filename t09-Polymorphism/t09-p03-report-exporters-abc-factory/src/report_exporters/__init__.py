"""Run the report exporter sample."""

from .exporters import (
    CsvExporter,
    Exporter,
    HtmlExporter,
    JsonExporter,
    UnsupportedFormatError,
    get_exporter,
)

__all__ = [
    "CsvExporter",
    "Exporter",
    "HtmlExporter",
    "JsonExporter",
    "UnsupportedFormatError",
    "get_exporter",
    "main",
]


def main() -> None:
    """Export the same rows as CSV and JSON, then try PDF."""
    rows = [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]

    print(get_exporter("csv").export(rows))
    print(get_exporter("json").export(rows))

    try:
        get_exporter("pdf")
    except UnsupportedFormatError as error:
        print(f"UnsupportedFormatError: {error}")


if __name__ == "__main__":
    main()
