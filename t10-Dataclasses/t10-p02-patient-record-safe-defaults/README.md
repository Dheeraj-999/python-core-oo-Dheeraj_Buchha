# Patient Record with Safe Defaults

## Problem Description

Create `Patient(name, age, allergies)` where `allergies` defaults to an empty
list through `field(default_factory=list)`. Prove that two patients do not share
the same list.

## Industry Scenario

A clinic system once showed one patient's allergies on another patient's chart
because a mutable list was used as a shared default value.

## Design

- `default_factory=list` runs a new list for every construction.
- Appending to one patient's allergies leaves every other patient empty.
- The demo prints both records to make the isolation visible.

## Sample Input

```python
p1 = Patient("Asha", 34)
p1.allergies.append("penicillin")
p2 = Patient("Ravi", 41)
print(p1)
print(p2.allergies)
```

## Sample Output

```text
Patient(name='Asha', age=34, allergies=['penicillin'])
[]
```

## Concepts Used

- The mutable default trap
- `field(default_factory=...)`
- Per-instance state
- Dataclass generated `__init__` and `__repr__`

## How to Run

```bash
cd t10-Dataclasses/t10-p02-patient-record-safe-defaults
uv run patient-demo
```

## Learning Outcome

Learned to use a factory for mutable defaults so separate records never share
hidden state.
