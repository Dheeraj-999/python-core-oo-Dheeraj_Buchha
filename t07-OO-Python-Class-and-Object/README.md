# Topic 7 — OO Python: Class and Object

## Focus

Modeling real-world entities with classes, encapsulation, properties, class
versus instance state, custom exceptions, and special methods.

## Problems

| # | Problem | OO Focus | Difficulty |
| - | ------- | -------- | ---------- |
| 7.1 | [Savings Account Basics](t07-p01-savings-account-basics/) | Encapsulated state and validation | Easy |
| 7.2 | [Employee Directory Record](t07-p02-employee-directory-record/) | `__str__` versus `__repr__` | Easy |
| 7.3 | [Shopping Cart with Shared Tax Configuration](t07-p03-shopping-cart-shared-tax-configuration/) | Class attributes, classmethods and staticmethods | Intermediate |
| 7.4 | [Parking Lot Management](t07-p04-parking-lot-management/) | Stateful objects and custom exceptions | Intermediate |
| 7.5 | [Money Value Object for a Billing System](t07-p05-money-value-object-billing-system/) | Immutability and operator overloading | Hard |

## Object Design Patterns

| Need | Feature | Example in this topic |
| ---- | ------- | --------------------- |
| Protect an object's rules | Private state and methods | Savings account balance |
| Format for users and developers | `__str__` and `__repr__` | Employee directory record |
| Share configuration across objects | Class attributes | Shopping cart GST rate |
| Build alternative constructors | `@classmethod` | `Cart.from_items()` |
| Reuse behaviour without object state | `@staticmethod` | `Cart.format_money()` |
| Expose derived values safely | Read-only properties | Cart totals and free slots |
| Signal domain failures | Custom exceptions | Full lot and invalid ticket |
| Model a domain value | Immutability and operator overloading | `Money` arithmetic |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t07-OO-Python-Class-and-Object/t07-p01-savings-account-basics
uv run savings-account
```

## Learning Outcomes

- Keep object state valid by routing changes through methods.
- Choose readable `__str__` output and unambiguous `__repr__` output.
- Distinguish class state from instance state.
- Use classmethods, staticmethods and computed properties appropriately.
- Represent domain failures with dedicated exception types.
- Build immutable value objects that are safe in sets and as dictionary keys.
