# Department-wise Salary Revision

## Problem Description

HR approves a 10 percent raise for the Engineering department only. Use a dict
comprehension to produce a mapping of employee name to revised salary (rounded
to whole rupees) for Engineering employees.

## Industry Scenario

Bulk compensation updates must be explicit about who is affected. A dict
comprehension both selects the eligible department and applies the raise
without mutating the original payroll records.

## Algorithm

1. Walk the employee dictionary with `.items()`.
2. Keep only employees whose `dept` is `"Eng"`.
3. Multiply salary by `1 + raise_percent / 100`.
4. Round to whole rupees and use the name as the new key.

## Sample Input

```python
{
    'Asha': {'dept': 'Eng', 'salary': 80000},
    'Ravi': {'dept': 'HR', 'salary': 50000},
    'Meena': {'dept': 'Eng', 'salary': 90000},
}
```

## Sample Output

```text
{'Asha': 88000, 'Meena': 99000}
```

## Why a Dict Comprehension?

The output is naturally a mapping of employee to salary. A dict comprehension
builds that mapping in one pass, filters by department inline, and preserves
the input order of the surviving employees.

## Concepts Used

- Dict comprehensions
- Dictionary iteration with `.items()`
- Conditional filtering inside a comprehension
- Numeric rounding
- Immutable bulk updates

## How to Run

```bash
uv run python -m salary_revision.revision
```

## Learning Outcome

Learned to perform bulk data updates with dict comprehensions while leaving
the source records unchanged.
