# Payment Provider Loader from Configuration

## Problem Description

Load a payment provider module only when its configured name is selected.
`get_provider(name)` uses `importlib.import_module`; unknown names raise
`ProviderNotFoundError` and list the supported providers.

## Industry Scenario

A checkout service selects Razorpay in India and Stripe elsewhere without
loading every provider module at application startup.

## Available Providers

- `razorpay`
- `stripe`

Provider modules expose `charge(amount)`, which returns a confirmation
message. Unknown names produce:

```text
'paypal' not found. Available: razorpay, stripe
```

## Sample Input

```python
print(get_provider("razorpay").charge(500))
get_provider("paypal")
```

## Sample Output

```text
Charged 500 via razorpay
ProviderNotFoundError: 'paypal' not found. Available: razorpay, stripe
```

## Concepts Used

- Package and subpackage imports
- `importlib.import_module`
- Configuration-driven provider selection
- Custom exceptions for invalid configuration
- Lazy loading to avoid importing unused providers

## How to Run

```bash
uv run payment-provider-loader
```

## Learning Outcome

Learned to make integrations selectable from configuration while importing
only the chosen provider and reporting unsupported names explicitly.
