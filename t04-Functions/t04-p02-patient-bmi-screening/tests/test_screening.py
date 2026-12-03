import pytest
from patient_bmi_screening import bmi_and_category


@pytest.mark.parametrize(
    ("weight", "height", "expected"),
    [
        (70, 1.75, (22.86, "Normal")),
        (95, 1.70, (32.87, "Obese")),
        (60, 1.8, (18.52, "Normal")),
        (81, 1.8, (25.0, "Overweight")),
        (97.2, 1.8, (30.0, "Obese")),
    ],
)
def test_bmi_and_category(
    weight: float,
    height: float,
    expected: tuple[float, str],
) -> None:
    assert bmi_and_category(weight, height) == expected


@pytest.mark.parametrize(
    ("weight", "height"),
    [(0, 1.7), (-1, 1.7), (70, 0), (70, -1), (float("nan"), 1.7)],
)
def test_invalid_measurements_raise_value_error(
    weight: float,
    height: float,
) -> None:
    with pytest.raises(ValueError):
        bmi_and_category(weight, height)
