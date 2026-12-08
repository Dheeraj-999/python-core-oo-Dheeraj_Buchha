# ATM Withdrawal Flow

## Problem Description

Write `atm_withdraw(balance, user_input)` using `try`/`except`/`else`. Handle
non-numeric input and insufficient funds with friendly messages instead of
crashing.

## Industry Scenario

An ATM must not crash when a customer types letters instead of an amount or asks
for more than the balance. Customers need a clear message, not a traceback.

## Design

- `int(user_input)` sits inside `try`, because it is the only line that can fail.
- `except ValueError` catches non-numeric input and returns a friendly message.
- `else` runs only when conversion succeeded, so the balance check stays separate.
- A bare `except` is avoided so real bugs are not hidden.
- The function returns a message, which keeps printing in the caller.

## Sample Input

```python
atm_withdraw(2000, "500")
atm_withdraw(2000, "abc")
atm_withdraw(2000, "2500")
```

## Sample Output

```text
Dispensed 500. Balance: 1500
Please enter a valid number
Insufficient funds. Balance: 2000
```

## Concepts Used

- `try`/`except`/`else`
- Catching specific exceptions
- Input validation at the boundary
- User-friendly error messages

## How to Run

```bash
cd t11-Exception-Handling/t11-p01-atm-withdrawal-flow
uv run atm-demo
```

## Learning Outcome

Learned to catch only the exception that is expected and to keep the success
path in the `else` block.
