# Payroll for Engineers and Managers

## Problem Description

Create an `Employee` base class and extend it for `Engineer` and `Manager`.
Both subclasses should reuse parent logic with `super()`.

## Industry Scenario

Payroll treats engineers and managers differently, but both share common
employee data such as name and base salary.

## Solution

- `Employee` stores shared data and returns base monthly pay.
- `Engineer` extends pay with a performance bonus percentage.
- `Manager` extends pay with a team allowance per direct report.
- Both subclasses use `super().__init__()` and `super().monthly_pay()`.

## Sample Input

```python
Engineer("Asha", 80000, bonus_pct=10).monthly_pay()
Manager("Ravi", 100000, team_size=5).monthly_pay()
```

## Sample Output

```text
88000.0
110000
```

## How to Run

```bash
cd t08-Inheritance/t08-p02-payroll-engineers-managers
uv run payroll-demo
```

## Learning Outcome

Learned how to use `super()` to extend parent behavior without duplicating
common employee logic.
