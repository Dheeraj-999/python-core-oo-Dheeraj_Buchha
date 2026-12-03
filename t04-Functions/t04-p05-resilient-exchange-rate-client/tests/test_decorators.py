from collections.abc import Callable

import pytest
from resilient_exchange_rate_client import retry, ttl_cache


def test_retry_retries_failures_and_preserves_function_metadata(
    capsys: pytest.CaptureFixture[str],
) -> None:
    attempts = 0
    delays: list[float] = []

    @retry(times=3, sleep=delays.append, delay_seconds=0.25)
    def get_rate(currency: str) -> float:
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise ConnectionError(currency)
        return 83.2

    assert get_rate("USD") == 83.2
    assert get_rate.__name__ == "get_rate"
    assert attempts == 3
    assert delays == [0.25, 0.25]
    assert capsys.readouterr().out.splitlines() == [
        "attempt 1 failed",
        "attempt 2 failed",
    ]


def test_retry_reraises_after_maximum_attempts() -> None:
    attempts = 0

    @retry(times=2, sleep=lambda _: None)
    def failing_call() -> None:
        nonlocal attempts
        attempts += 1
        raise TimeoutError("service unavailable")

    with pytest.raises(TimeoutError, match="service unavailable"):
        failing_call()
    assert attempts == 2


def test_ttl_cache_reuses_success_and_expires_at_deadline(
    capsys: pytest.CaptureFixture[str],
) -> None:
    now = 0.0
    calls = 0

    @ttl_cache(seconds=60, clock=lambda: now)
    def get_rate(currency: str) -> float:
        nonlocal calls
        calls += 1
        return 83.2

    assert get_rate("USD") == 83.2
    now = 10
    assert get_rate("USD") == 83.2
    assert get_rate.__name__ == "get_rate"
    assert calls == 1
    assert capsys.readouterr().out == "cache hit\n"

    now = 60
    assert get_rate("USD") == 83.2
    assert calls == 2


def test_ttl_cache_does_not_store_failed_results() -> None:
    now = 0.0
    calls = 0

    @ttl_cache(seconds=60, clock=lambda: now)
    def unreliable() -> int:
        nonlocal calls
        calls += 1
        raise ConnectionError("temporary")

    for _ in range(2):
        with pytest.raises(ConnectionError):
            unreliable()
    assert calls == 2


@pytest.mark.parametrize(
    ("factory", "argument"),
    [(retry, 0), (ttl_cache, 0)],
)
def test_decorators_reject_invalid_limits(
    factory: Callable[..., object],
    argument: int,
) -> None:
    with pytest.raises(ValueError):
        factory(argument)
