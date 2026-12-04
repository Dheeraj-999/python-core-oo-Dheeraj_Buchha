# Logistics Unit Conversion Module

## Problem Description

Create an importable `logistics.units` module with conversion constants,
`km_to_miles` and `kg_to_lb`, plus a command-line entry point protected by a
`__name__ == "__main__"` guard.

## Industry Scenario

A shipping company uses the same distance and weight conversions in multiple
services, while also needing a quick command-line conversion tool.

## Sample Input

```text
python -m logistics.units 5 km
```

## Sample Output

```text
3.11 miles
```

Supported units are `km` and `kg`. Importing `logistics.units` defines its
functions and constants without printing or invoking the command-line parser.

## Concepts Used

- Module-level conversion constants
- Imports with no import-time side effects
- The `if __name__ == "__main__":` execution guard
- Command-line argument parsing

## How to Run

```bash
uv run --directory t05-p02-logistics-unit-conversion python -m logistics.units 5 km
```

## Learning Outcome

Learned to make one module both reusable through imports and executable as a
small command-line program.
