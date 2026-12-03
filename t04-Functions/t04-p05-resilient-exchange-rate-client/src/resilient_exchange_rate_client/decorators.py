"""Retry and cache decorators with injectable timing dependencies."""

from __future__ import annotations

from collections.abc import Callable
from functools import wraps
from math import isfinite
from time import monotonic
from time import sleep as time_sleep
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")
CacheKey = tuple[object, ...]


def retry(
    times: int = 3,
    *,
    sleep: Callable[[float], None] = time_sleep,
    delay_seconds: float = 1.0,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Retry a failing function up to ``times`` total attempts."""
    if not isinstance(times, int) or isinstance(times, bool) or times < 1:
        raise ValueError("times must be a positive integer")
    if not isfinite(delay_seconds) or delay_seconds < 0:
        raise ValueError("delay_seconds must be a finite non-negative number")

    def decorate(function: Callable[P, R]) -> Callable[P, R]:
        @wraps(function)
        def wrapped(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except Exception:
                    if attempt == times:
                        raise
                    print(f"attempt {attempt} failed")
                    sleep(delay_seconds)
            raise RuntimeError("unreachable retry state")

        return wrapped

    return decorate


def ttl_cache(
    seconds: float = 60,
    *,
    clock: Callable[[], float] = monotonic,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Cache successful calls for ``seconds`` using an injected clock."""
    if not isfinite(seconds) or seconds <= 0:
        raise ValueError("seconds must be a finite positive number")

    def decorate(function: Callable[P, R]) -> Callable[P, R]:
        cache: dict[CacheKey, tuple[float, R]] = {}

        @wraps(function)
        def wrapped(*args: P.args, **kwargs: P.kwargs) -> R:
            key: CacheKey = (args, tuple(sorted(kwargs.items())))
            cached = cache.get(key)
            now = clock()
            if cached is not None and now < cached[0]:
                print("cache hit")
                return cached[1]

            result = function(*args, **kwargs)
            cache[key] = (clock() + seconds, result)
            return result

        return wrapped

    return decorate
