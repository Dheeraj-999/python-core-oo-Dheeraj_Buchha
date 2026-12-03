# Topic 4 — Functions

## Focus

Designing clear function APIs with default, keyword-only and variadic
parameters, returning related values, and using first-class functions,
closures and decorators.

## Problems

| # | Problem | Function Focus | Difficulty |
| - | ------- | -------------- | ---------- |
| 4.1 | [Forex Currency Converter](t04-p01-forex-currency-converter/) | Default and keyword-only arguments | Easy |
| 4.2 | [Patient BMI Screening](t04-p02-patient-bmi-screening/) | Multiple return values and validation | Easy |
| 4.3 | [Multi-Channel Alert Dispatcher](t04-p03-multi-channel-alert-dispatcher/) | `*args` and `**kwargs` | Intermediate |
| 4.4 | [Composable Discount Rules Engine](t04-p04-composable-discount-rules-engine/) | First-class functions and closures | Intermediate |
| 4.5 | [Resilient Exchange-Rate Client](t04-p05-resilient-exchange-rate-client/) | Decorators, retries and TTL caching | Hard |

## Function Design Patterns

| Need | Function feature | Example in this topic |
| ---- | ---------------- | --------------------- |
| Safe and clear options | Defaults and keyword-only parameters | Optional conversion fee |
| Return related results | Tuple return value | BMI and category |
| Accept a variable number of values | `*args` and `**kwargs` | Alert recipients and metadata |
| Compose business logic | First-class functions and closures | Discount rule factories |
| Add reusable call behavior | Decorators | Retry and TTL cache |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t04-p01-forex-currency-converter
uv run forex-currency-converter
```

## Learning Outcomes

- Design safe APIs with default and keyword-only parameters.
- Validate function inputs and return related values together.
- Use variadic arguments to support flexible internal APIs.
- Compose reusable business rules with closures.
- Build testable retry and cache decorators around external calls.