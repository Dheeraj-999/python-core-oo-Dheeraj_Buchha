# Checkout with Card, UPI and Wallet

## Problem Description

Implement `CardPayment`, `UpiPayment` and `WalletPayment`, each with a
`pay(amount) -> str` method. Write `checkout(methods, amount)` that relies on
duck typing only.

## Industry Scenario

A checkout page supports several payment methods with different fees and rules.
The checkout code must not change when a new payment method is added.

## Design

- Each payment class exposes the same `pay(amount)` method.
- `checkout()` never checks types; any object that can `pay` works.
- Card adds a two percent processing fee.
- UPI charges no fee.
- Wallet deducts from its stored balance and rejects insufficient funds.

## Sample Input

```python
methods = [
    CardPayment("1234"),
    UpiPayment("asha@upi"),
    WalletPayment(balance=700),
]
checkout(methods, 500)
```

## Sample Output

```text
['Card ****1234 charged 500.00 (fee 10.00)',
 'UPI asha@upi paid 500.00 (fee 0.00)',
 'Wallet debited 500.00 (balance left 200.00)']
```

## Concepts Used

- Duck typing
- Open-closed principle
- Polymorphic collections
- Small, independent payment objects

## How to Run

```bash
cd t09-Polymorphism/t09-p02-checkout-payment-methods
uv run checkout-demo
```

## Learning Outcome

Learned to accept any object with the right method instead of locking checkout
code to a fixed list of payment classes.
