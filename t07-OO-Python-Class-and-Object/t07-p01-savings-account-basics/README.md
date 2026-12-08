# Savings Account Basics

## Problem Description

Model a bank account with `owner`, a read-only `balance`, `deposit(amount)` and
`withdraw(amount)`. Both operations reject non-positive amounts, and
`withdraw` raises `ValueError` when the requested amount exceeds the balance.

## Industry Scenario

A retail bank's mobile app needs an account object that tracks balance and
refuses withdrawals larger than the available funds.

## Design

- The balance is stored in a private `_balance` attribute and exposed through a
  read-only `balance` property.
- Amounts are converted to `Decimal` so money arithmetic does not inherit
  binary floating-point rounding errors.
- Deposits and withdrawals return the new balance so callers can update a UI
  without reading the property again.
- Every state change passes through a method that enforces the account rules.

## Sample Input

```python
acc = Account("Asha", 1000)
acc.deposit(500)
acc.withdraw(200)
print(acc.balance)
acc.withdraw(5000)
```

## Sample Output

```text
1300
ValueError: Insufficient balance
```

## Concepts Used

- Encapsulation and private state
- Read-only properties
- Input validation and domain rules
- Decimal-based money arithmetic
- Custom error messages

## How to Run

```bash
uv run savings-account
```

## Learning Outcome

Learned to keep an object's state valid by routing every change through
methods that enforce the business rules.
