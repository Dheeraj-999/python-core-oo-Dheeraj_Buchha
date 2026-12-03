"""Calculate body mass index and its screening category."""

from __future__ import annotations

from math import isfinite


def bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]:
    """Return rounded BMI and category, rejecting invalid measurements."""
    if not isfinite(weight_kg) or weight_kg <= 0:
        raise ValueError("weight_kg must be a finite positive number")
    if not isfinite(height_m) or height_m <= 0:
        raise ValueError("height_m must be a finite positive number")

    bmi = weight_kg / height_m**2
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return round(bmi, 2), category


if __name__ == "__main__":
    print(bmi_and_category(70, 1.75))
    print(bmi_and_category(95, 1.70))
