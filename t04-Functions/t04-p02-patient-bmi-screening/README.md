# Patient BMI Screening

## Problem Description

Calculate a patient's body mass index (BMI) at check-in and return both the
rounded BMI and its screening category.

## Industry Scenario

A clinic app computes BMI from a patient's weight and height, then displays a
category to help the doctor during screening.

## Function Signature

```python
bmi_and_category(weight_kg, height_m) -> tuple[float, str]
```

Inputs must be finite positive numbers. The BMI is calculated as
`weight_kg / height_m ** 2`. The category uses the unrounded BMI:

- Below 18.5: `Underweight`
- Below 25: `Normal`
- Below 30: `Overweight`
- Otherwise: `Obese`

## Sample Input

```python
bmi_and_category(70, 1.75)
bmi_and_category(95, 1.70)
```

## Sample Output

```text
(22.86, 'Normal')
(32.87, 'Obese')
```

## Algorithm

1. Reject non-finite or non-positive weight and height.
2. Calculate BMI from the original measurements.
3. Select a category using the unrounded BMI.
4. Return the BMI rounded to two decimal places and the category.

## Concepts Used

- Returning related values in a tuple
- Validating inputs at a function boundary
- Conditional category selection
- Rounding a numeric result

## How to Run

```bash
uv run python -m patient_bmi_screening.screening
```

## Learning Outcome

Learned to return multiple related values cleanly while validating inputs
before calculation.
