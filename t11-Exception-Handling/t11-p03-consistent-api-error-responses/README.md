# Consistent API Error Responses

## Problem Description

Create `AppError` with subclasses `UserNotFound` (404) and `ServiceUnavailable`
(503). Write `to_response(exc) -> (status, body)`. Wrap a low-level `TimeoutError`
using `raise ServiceUnavailable(...) from exc` and log the original cause without
exposing it. Unknown exceptions return a generic 500.

## Industry Scenario

A public API leaked database error text to clients and returned different error
shapes from different endpoints. The platform team wants one error contract.

## Design

- `AppError` owns the shared `status`, `code` and response body shape.
- `UserNotFound` and `ServiceUnavailable` set their own status and code.
- `to_response()` converts known errors and hides unknown ones behind a 500.
- `raise ServiceUnavailable("orders") from exc` keeps the timeout as `__cause__`.
- `logger.error()` records the original cause for operators only.
- A `NullHandler` keeps the demo output focused on responses.

## Sample Input

```python
to_response(UserNotFound(42))
to_response(ServiceUnavailable("orders"))  # raised from TimeoutError
to_response(ValueError("db password is x"))
```

## Sample Output

```text
(404, {'error': {'code': 'USER_NOT_FOUND', 'message': 'User 42 not found'}})
(503, {'error': {'code': 'SERVICE_UNAVAILABLE', 'message': 'orders is unavailable'}})
(500, {'error': {'code': 'INTERNAL', 'message': 'Internal server error'}})
```

## Concepts Used

- Custom exception hierarchies
- Error codes and HTTP status mapping
- Exception chaining with `raise ... from`
- Logging the cause instead of returning it
- Avoiding internal detail leaks

## How to Run

```bash
cd t11-Exception-Handling/t11-p03-consistent-api-error-responses
uv run errors-demo
```

## Learning Outcome

Learned to give every endpoint one error shape and to keep internal failure
details in logs rather than API responses.
