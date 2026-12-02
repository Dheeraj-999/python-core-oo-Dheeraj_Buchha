# Employee Payslip Generator

## Problem Description

Generate an employee payslip by calculating gross salary, Provident Fund (PF) deduction and net pay using basic salary and HRA percentage.

## Calculation Details

| Component    | Calculation                |
| ------------ | -------------------------- |
| HRA          | Basic Salary × HRA % / 100 |
| Gross Salary | Basic Salary + HRA         |
| PF           | Basic Salary × PF % / 100  |
| Net Pay      | Gross Salary - PF          |

## Sample Input

```text
Name: Asha
Basic Salary: 50000
HRA Percentage: 40
PF Percentage: 12
```

## Sample Output

```text
Employee : Asha
Gross    : 70000.00
PF       : 6000.00
Net pay  : 64000.00
```

## Concepts Used

- Variables and Data Types
- User Input and Type Conversion
- Arithmetic Operators
- Floating-Point Numbers
- F-Strings for Formatted Output

## How to Run

```bash
uv run python main.py
```

## Learning Outcome

Learned to implement payroll calculations using arithmetic operations and display a formatted employee payslip using Python.
