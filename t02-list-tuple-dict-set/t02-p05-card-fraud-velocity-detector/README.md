# Card Fraud Velocity Detector

## Problem Description

A payments company flags a card when it makes more than 3 transactions within
60 seconds, or uses 3 or more distinct devices within 10 minutes. Process
transactions in time order and emit the first transaction that breaks each
rule.

## Industry Scenario

Sliding-window rules are the backbone of fraud detection, rate limiting and
abuse prevention. The same pattern answers questions such as "how many login
attempts happened in the last minute?" without rescanning all history.

## Algorithm

1. Keep a `deque` of recent timestamps per card.
2. Before adding a transaction, evict timestamps older than 60 seconds.
3. If the window holds more than 3 transactions, emit `VELOCITY` once.
4. Keep a second `deque` of `(timestamp, device)` pairs per card.
5. Evict device events older than 600 seconds.
6. If the window contains 3 or more distinct devices, emit `DEVICE_HOPPING`.
7. Use per-rule flag sets so each card is reported only once per rule.

## Sample Input

```python
[
    ('T1', 'C1', 'D1', 0),
    ('T2', 'C1', 'D1', 10),
    ('T3', 'C1', 'D1', 20),
    ('T4', 'C1', 'D1', 30),
    ('T5', 'C2', 'D1', 35),
    ('T6', 'C2', 'D2', 100),
    ('T7', 'C2', 'D3', 200),
]
```

## Sample Output

```text
[('T4', 'VELOCITY'), ('T7', 'DEVICE_HOPPING')]
```

## Why a Deque?

A deque supports **O(1)** appends on the right and **O(1)** removals from the
left, which is exactly the sliding-window access pattern. A list would make
the left removal **O(n)**, turning a high-volume fraud stream into a
quadratic scan.

## Concepts Used

- Sliding-window algorithms
- `collections.deque` for efficient eviction
- Dictionaries of deques and sets
- Set-based distinct counting
- Time-ordered event processing
- Fraud and rate-limit rule design

## How to Run

```bash
uv run python -m fraud_velocity_detector.detector
```

## Learning Outcome

Learned to implement sliding-window fraud rules and to choose `deque` over
`list` when events must be efficiently evicted from the front of a window.
