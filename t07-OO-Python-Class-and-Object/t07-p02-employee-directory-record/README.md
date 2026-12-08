# Employee Directory Record

## Problem Description

Create `Employee(emp_id, name, dept, salary)` with two string representations:
`__str__` for people and `__repr__` for developers.

## Industry Scenario

An HR directory prints employees in lists and logs. Users need a readable
format, while developers need output that shows the exact fields and values.

## Design

- `__str__` returns `Asha (101) - Engineering`, suitable for a directory list.
- `__repr__` returns `Employee(emp_id=101, name='Asha', ...)`, suitable for
  logs and interactive debugging.
- The record is a frozen dataclass, so accidentally changing an employee's
  identity is prevented.
- Validation rejects invalid IDs, empty names or departments, and negative
  salaries.

## Sample Input

```python
e = Employee(101, "Asha", "Engineering", 80000)
print(e)
print(repr(e))
```

## Sample Output

```text
Asha (101) - Engineering
Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)
```

## Concepts Used

- `__str__` versus `__repr__`
- Dataclasses and frozen instances
- Input validation
- Debugging-friendly object output

## How to Run

```bash
uv run employee-record
```

## Learning Outcome

Learned why user-facing formatting and developer-facing representation should
be designed separately.
