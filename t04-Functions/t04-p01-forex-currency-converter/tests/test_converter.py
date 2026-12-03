import pytest
from forex_currency_converter import convert


def test_convert_with_default_rates_and_fee() -> None:
    assert convert(100) == 8300.00
    assert convert(100, fee_pct=1.5) == 8424.50


def test_convert_with_custom_rate_table() -> None:
    rates = {"USD": 1.0, "EUR": 0.92, "INR": 83.0}

    assert convert(10, "EUR", "INR", rates) == 902.17


def test_convert_rejects_missing_or_invalid_rates() -> None:
    with pytest.raises(ValueError, match="present"):
        convert(100, rates={"USD": 1.0})
    with pytest.raises(ValueError, match="finite positive"):
        convert(100, rates={"USD": 1.0, "INR": 0.0})


def test_fee_is_keyword_only() -> None:
    with pytest.raises(TypeError):
        convert(100, "USD", "INR", None, 1.5)  # type: ignore[call-arg]
