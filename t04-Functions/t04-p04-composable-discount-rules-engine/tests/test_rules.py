from collections.abc import Callable

import pytest
from composable_discount_rules_engine import (
    apply_discounts,
    flat_off,
    min_price,
    percent_off,
)


def test_discount_rules_match_examples() -> None:
    rules = [percent_off(10), flat_off(100), min_price(500)]

    assert apply_discounts(2000.0, rules) == 1700.0
    assert apply_discounts(550.0, rules) == 500.0


def test_rules_are_applied_in_order() -> None:
    assert apply_discounts(100, [flat_off(50), percent_off(10)]) == 45
    assert apply_discounts(100, [percent_off(10), flat_off(50)]) == 40


@pytest.mark.parametrize(
    ("factory", "argument"),
    [(percent_off, -1), (percent_off, 101), (flat_off, -1), (min_price, -1)],
)
def test_invalid_rule_parameters_raise_value_error(
    factory: Callable[[float], Callable[[float], float]],
    argument: float,
) -> None:
    with pytest.raises(ValueError):
        factory(argument)


def test_invalid_input_price_raises_value_error() -> None:
    with pytest.raises(ValueError, match="price"):
        apply_discounts(float("inf"), [])
