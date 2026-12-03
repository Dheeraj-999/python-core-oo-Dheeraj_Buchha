"""
Problem 2.1: Hospital OPD Queue Manager

Process OPD operations on a Python list.
- register: add patient to the back of the queue
- emergency: insert patient at the front of the queue
- cancel: remove a patient from the waiting queue
- next: serve the first patient in the queue

A list is the right collection here because the queue is ordered and small.
The only weakness is pop(0): it is O(n) because every remaining element has
to shift one slot to the left. A collections.deque would make that O(1).
"""

from __future__ import annotations


def process_opd_operations(operations: list[tuple[str, ...]]) -> dict[str, list[str]]:
    """Process OPD queue operations and return served and waiting patients."""
    queue: list[str] = []  # Waiting patients; index 0 is the next patient
    served: list[str] = []  # Patients already called, kept for reporting

    for operation in operations:
        action = operation[0]  # The first tuple item selects the command

        if action == "register":
            # Normal arrival: join the back of the queue - O(1)
            queue.append(operation[1])

        elif action == "emergency":
            # Emergency case jumps to the front - O(n) because of shifting
            queue.insert(0, operation[1])

        elif action == "cancel":
            patient = operation[1]
            # Cancellation only affects patients who are still waiting
            if patient in queue:
                queue.remove(patient)

        elif action == "next":
            if queue:
                # pop(0) is O(n): all remaining patients shift left by one.
                # In production a deque.popleft() would be the O(1) choice.
                served.append(queue.pop(0))

        else:
            # Fail fast on unknown commands instead of silently ignoring them
            raise ValueError(f"Unknown operation: {action}")

    return {"served": served, "waiting": queue}


if __name__ == "__main__":
    operations = [
        ("register", "Ravi"),
        ("register", "Meena"),
        ("emergency", "Kiran"),
        ("next",),
        ("cancel", "Meena"),
        ("next",),
    ]

    result = process_opd_operations(operations)
    print(f"served = {result['served']}")
    print(f"waiting = {result['waiting']}")
