# Resilient Exchange-Rate Client

## Problem Description

Wrap an exchange-rate API call with a retry decorator and a time-to-live cache.
Retries handle transient failures; caching avoids repeating successful paid
requests during the cache window.

## Industry Scenario

A fintech app calls a flaky exchange-rate API. It should retry a failed call
up to three attempts and cache successful results for 60 seconds.

## Decorators

```python
@ttl_cache(seconds=60)
@retry(times=3)
```

Place `@ttl_cache` outermost and `@retry` directly on the underlying function
so only successful results are cached:

```python
@ttl_cache(seconds=60, clock=clock)
@retry(times=3, sleep=sleep)
def get_rate(currency):
    ...
```

The clock and sleep callables can be injected into their decorators. The
retry delay defaults to one second and can be set to zero for immediate
retries.

## Sample Output

```text
attempt 1 failed
attempt 2 failed
83.2
cache hit
83.2
underlying calls = 3
```

The example client uses a fake clock and sleep function, so it runs without
waiting in real time. The second successful call occurs 10 seconds later and
is served from the 60-second cache.

## Algorithm

1. `retry(times)` wraps a call and retries failures, reporting each retry.
2. The final exception is re-raised if all attempts fail.
3. `ttl_cache(seconds)` stores successful return values by arguments.
4. The injected clock determines whether each cached value is still valid.
5. Cache hits return the stored result without calling the wrapped function.

Cache keys require hashable positional and keyword argument values.

## Concepts Used

- Decorators and closures
- `functools.wraps`
- `ParamSpec` and `TypeVar` for typed wrappers
- Injected clock and sleep dependencies
- Retry handling and TTL caching

## How to Run

```bash
uv run resilient-exchange-rate-client
```

## Learning Outcome

Learned to combine decorators and closures to make external service calls
more resilient and reduce repeated API costs.
