"""Report exporters built on an abstract base class and a small factory."""

import json
from abc import ABC, abstractmethod


class UnsupportedFormatError(Exception):
    """Raised when no exporter exists for the requested extension."""


class Exporter(ABC):
    """Abstract export format.

    Instantiating this class directly fails because ``export`` is abstract.
    """

    @abstractmethod
    def export(self, rows: list[dict]) -> str:
        """Return the rows rendered in this exporter's format."""


class CsvExporter(Exporter):
    """Comma-separated values exporter."""

    def export(self, rows: list[dict]) -> str:
        # Use the first row's keys as the column order.
        if not rows:
            return ""

        columns = list(rows[0].keys())
        lines = [",".join(columns)]
        for row in rows:
            lines.append(",".join(str(row[column]) for column in columns))
        return "\n".join(lines)


class JsonExporter(Exporter):
    """JSON array exporter."""

    def export(self, rows: list[dict]) -> str:
        # json.dumps gives the exact bracketed output used in the sample.
        return json.dumps(rows)


class HtmlExporter(Exporter):
    """Simple HTML table exporter."""

    def export(self, rows: list[dict]) -> str:
        if not rows:
            return "<table></table>"

        columns = list(rows[0].keys())
        header = "".join(f"<th>{column}</th>" for column in columns)
        body = ""
        for row in rows:
            cells = "".join(f"<td>{row[column]}</td>" for column in columns)
            body += f"<tr>{cells}</tr>"
        return f"<table><tr>{header}</tr>{body}</table>"


def get_exporter(extension: str) -> Exporter:
    """Return the exporter matching an extension.

    The factory is the only place that knows the supported formats, so new
    formats can be added without changing callers.
    """
    key = extension.lower().lstrip(".")
    exporters: dict[str, type[Exporter]] = {
        "csv": CsvExporter,
        "json": JsonExporter,
        "html": HtmlExporter,
    }
    try:
        return exporters[key]()
    except KeyError:
        # Keep the documented order: csv, json, html.
        supported = ", ".join(exporters)
        raise UnsupportedFormatError(
            f"'{key}' is not supported. Use: {supported}"
        ) from None
