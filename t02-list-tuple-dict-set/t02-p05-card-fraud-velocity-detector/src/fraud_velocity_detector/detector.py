"""
Problem 2.5: Card Fraud Velocity Detector

Flag a card when:
- more than 3 transactions occur within 60 seconds (VELOCITY)
- 3 or more distinct devices are used within 10 minutes (DEVICE_HOPPING)

Emit the first transaction that breaks each rule for a card.

Each card gets its own sliding window. A deque is the right structure here:
old events are removed from the left and new events are appended on the
right, both in O(1). A plain list would make the left removal O(n).
"""

from __future__ import annotations

from collections import deque

Transaction = tuple[str, str, str, int]  # (txn_id, card, device, timestamp)

VELOCITY_WINDOW_SECONDS = 60
VELOCITY_MAX_TRANSACTIONS = 3
DEVICE_WINDOW_SECONDS = 10 * 60
DEVICE_HOPPING_THRESHOLD = 3


def detect_fraud(transactions: list[Transaction]) -> list[tuple[str, str]]:
    """Detect velocity and device-hopping fraud signals."""
    # Per-card state: recent timestamps, recent (timestamp, device) pairs,
    # and flags so each rule is reported only once per card.
    velocity_windows: dict[str, deque[int]] = {}
    device_windows: dict[str, deque[tuple[int, str]]] = {}
    velocity_flagged: set[str] = set()
    device_flagged: set[str] = set()
    alerts: list[tuple[str, str]] = []

    for txn_id, card, device, ts in transactions:
        # ---------- Rule 1: transaction velocity ----------
        vel_window = velocity_windows.setdefault(card, deque())

        # Drop timestamps that have fallen outside the 60-second window.
        while vel_window and ts - vel_window[0] > VELOCITY_WINDOW_SECONDS:
            vel_window.popleft()

        vel_window.append(ts)

        # More than 3 transactions inside the window is the first violation.
        if card not in velocity_flagged and len(vel_window) > VELOCITY_MAX_TRANSACTIONS:
            alerts.append((txn_id, "VELOCITY"))
            velocity_flagged.add(card)

        # ---------- Rule 2: device hopping ----------
        dev_window = device_windows.setdefault(card, deque())

        # Drop device events older than 10 minutes.
        while dev_window and ts - dev_window[0][0] > DEVICE_WINDOW_SECONDS:
            dev_window.popleft()

        dev_window.append((ts, device))

        # A set collapses repeated devices, so len() is the distinct count.
        distinct_devices = {seen_device for _, seen_device in dev_window}
        if (
            card not in device_flagged
            and len(distinct_devices) >= DEVICE_HOPPING_THRESHOLD
        ):
            alerts.append((txn_id, "DEVICE_HOPPING"))
            device_flagged.add(card)

    return alerts


if __name__ == "__main__":
    transactions = [
        ("T1", "C1", "D1", 0),
        ("T2", "C1", "D1", 10),
        ("T3", "C1", "D1", 20),
        ("T4", "C1", "D1", 30),
        ("T5", "C2", "D1", 35),
        ("T6", "C2", "D2", 100),
        ("T7", "C2", "D3", 200),
    ]

    print(detect_fraud(transactions))
