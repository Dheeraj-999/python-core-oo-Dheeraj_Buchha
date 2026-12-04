# Signup Form Validators Module

## Problem Description

Create a shared validation module with `is_valid_email(text)` and
`is_strong_password(text)`, then use both validators from `signup.py` to
produce a combined result.

## Industry Scenario

Three web applications were maintaining separate, inconsistent email and
password checks. A shared module gives them one validation policy to reuse.

## Validation Rules

- Email input must have a non-empty local part and a domain containing a dot.
- Passwords must contain at least eight characters, an uppercase letter, a
  digit, and a symbol.
- `signup(email, password)` returns `{"ok": bool, "errors": list[str]}`.
- Errors appear in a stable order: `invalid_email`, then `weak_password`.

## Sample Input

```python
signup("asha@x.com", "Passw0rd!")
signup("asha", "abc")
```

## Sample Output

```text
{'ok': True, 'errors': []}
{'ok': False, 'errors': ['invalid_email', 'weak_password']}
```

## Concepts Used

- Reusable modules and imports
- Separating validation policy from signup orchestration
- Small functions with clear return values

## How to Run

```bash
uv run signup-form-validators
```

## Learning Outcome

Learned to place shared functions in a module and import them into an
application instead of duplicating validation logic.
