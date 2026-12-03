"""Runnable demonstration of retrying and caching an exchange-rate call."""

from __future__ import annotations

from .decorators import retry, ttl_cache


def main() -> None:
    """Show retries and a cache hit without real sleeping."""
    current_time = 0.0
    underlying_calls = 0

    def clock() -> float:
        return current_time

    def sleep(delay: float) -> None:
        nonlocal current_time
        current_time += delay

    @ttl_cache(seconds=60, clock=clock)
    @retry(times=3, sleep=sleep)
    def get_rate(currency: str) -> float:
        nonlocal underlying_calls
        underlying_calls += 1
        if underlying_calls < 3:
            raise ConnectionError(f"Temporary failure for {currency}")
        return 83.2

    print(get_rate("USD"))
    current_time += 10
    print(get_rate("USD"))
    print(f"underlying calls = {underlying_calls}")
