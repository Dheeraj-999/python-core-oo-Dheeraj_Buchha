# Webhook Payload Validator Using Type Hints

## Problem Description

Validate payment webhook payloads received from an external payment provider.

Define a PaymentEvent schema using TypedDict and validate incoming dictionary values against the expected data types.

## Payment Event Schema

| Field    | Expected Type         | Requirement |
| -------- | --------------------- | ----------- |
| event_id | str                   | Required    |
| amount   | int                   | Required    |
| currency | Literal["INR", "USD"] | Required    |
| metadata | dict[str, str]        | Optional    |

## Sample Input

```python
{
    "event_id": 123,
    "amount": "500",
    "currency": "EUR"
}
```

## Sample Output

```text
[
 'event_id: expected str, got int',
 'amount: expected int, got str',
 'currency: expected one of INR, USD, got EUR'
]
```

## Validation Rules

- Define the PaymentEvent schema using TypedDict.
- Validate required fields.
- Allow metadata to be optional.
- Check field values against their expected types.
- Validate allowed currency values.
- Return all validation errors in a list.

## Concepts Used

- Dictionaries and Key-Value Pairs
- TypedDict
- Literal Types
- Optional Dictionary Fields
- Type Hints
- get_type_hints()
- get_origin()
- get_args()
- Runtime Type Validation

## How to Run

```bash
uv run python main.py
```

## Learning Outcome

Learned to perform runtime validation using Python type hints and TypedDict, and understand the concepts behind schema-based validation tools such as Pydantic and FastAPI.
