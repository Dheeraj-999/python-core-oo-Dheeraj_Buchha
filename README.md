# python-core-oo-Dheeraj_Buchha

# Topic 1: Python Syntax, Dynamic Typing and Type Hints

## Overview

This topic covers Python syntax, dynamic typing, control flow, operators,
f-strings and type hints through five practical programming problems.

## Problems Covered

| # | Problem | Description | Concepts |
| - | ------- | ----------- | -------- |
| 1.1 | [Electricity Bill by Tariff Slabs](t01-python-syntax-dynamic-typing-type-hints/t01-p01-electricity-bill-by-tariff-slabs/) | Calculate a bill from consumption slabs, fixed charges and validated input. | Conditions, operators, validation and f-strings |
| 1.2 | [Employee Payslip Generator](t01-python-syntax-dynamic-typing-type-hints/t01-p02-employee-payslip-generator/) | Calculate gross salary, deductions and net salary. | Variables, data types, arithmetic and f-strings |
| 1.3 | [Normalizing Vendor Price Feeds](t01-python-syntax-dynamic-typing-type-hints/t01-p03-normalizing-vendor-price-feeds/) | Normalize vendor prices provided as integers, floats, strings or `None`. | Dynamic typing, type checks, unions and `Decimal` |
| 1.4 | [Type-Safe Courier Rate Calculator](t01-python-syntax-dynamic-typing-type-hints/t01-p04-type-safe-courier-rate-calculator/) | Calculate courier charges by service, weight, zone and insurance. | Type hints, `Literal`, `Decimal` and defaults |
| 1.5 | [Webhook Payload Validator](t01-python-syntax-dynamic-typing-type-hints/t01-p05-webhook-payload-validator-using-type-hints/) | Validate payment webhook payloads with structured types. | `TypedDict`, `Literal`, optional fields and runtime validation |

## Key Learning Outcomes

- Use variables, data types, operators and conditional statements.
- Handle values that arrive in different runtime types.
- Write readable functions with useful type annotations.
- Validate inputs and raise appropriate exceptions.
- Use `Decimal` for accurate monetary calculations.
- Apply mypy, Ruff and Black to improve code quality.

## How to Run

Each problem is an independent `uv` workspace member. Run it from its
directory, for example:

```bash
cd t01-python-syntax-dynamic-typing-type-hints/t01-p01-electricity-bill-by-tariff-slabs
uv run python src/electricity_bill/main.py
```

See each problem's README for its exact module and examples.
