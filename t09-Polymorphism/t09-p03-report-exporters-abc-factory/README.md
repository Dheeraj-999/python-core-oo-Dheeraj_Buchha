# Report Exporters Using ABC and a Factory

## Problem Description

Define an abstract `Exporter` with `export(rows) -> str` and implement
`CsvExporter`, `JsonExporter` and `HtmlExporter`. `get_exporter(extension)`
returns the right object, while unsupported extensions raise
`UnsupportedFormatError`. Creating `Exporter` directly must fail.

## Industry Scenario

A reporting service exports the same data as CSV, JSON or HTML depending on the
client request, and new formats arrive every quarter.

## Design

- `Exporter` is an abstract base class, so it cannot be instantiated.
- Each exporter implements the same `export()` method.
- `get_exporter()` is a factory that maps extensions to classes.
- Adding a format means adding one class and one registry entry.
- Unknown extensions raise a clear domain error.

## Sample Input

```python
rows = [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
get_exporter("csv").export(rows)
get_exporter("json").export(rows)
get_exporter("pdf")
```

## Sample Output

```text
id,name
1,Asha
2,Ravi
[{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
UnsupportedFormatError: 'pdf' is not supported. Use: csv, json, html
```

## Concepts Used

- Abstract base classes
- The factory pattern
- Polymorphic output formats
- Custom exceptions
- Extensible design

## How to Run

```bash
cd t09-Polymorphism/t09-p03-report-exporters-abc-factory
uv run export-demo
```

## Learning Outcome

Learned to define a strict interface with an ABC and choose implementations
through a factory, keeping callers independent of concrete formats.
