# Hospital OPD Queue Manager

## Problem Description

A hospital outpatient desk registers patients in arrival order, but emergency
cases jump to the front and cancellations happen. Process a list of operations
on a Python list and report who was served and who is still waiting.

## Industry Scenario

The OPD desk is a real queue: order matters, new arrivals join the back, and
urgent cases need priority. The same pattern appears in call centres, print
spoolers and job schedulers.

## Operations

| Operation | Description |
| --------- | ----------- |
| `register` | Add a patient to the back of the queue |
| `emergency` | Insert a patient at the front of the queue |
| `cancel` | Remove a patient from the waiting queue |
| `next` | Serve the first patient in the queue |

## Algorithm

1. Keep a `queue` list for waiting patients and a `served` list for history.
2. `register` uses `append()` to add to the back.
3. `emergency` uses `insert(0, name)` to jump the queue.
4. `cancel` uses `remove(name)` only when the patient is still waiting.
5. `next` uses `pop(0)` to serve the patient at the front.

## Sample Input

```python
[
    ('register', 'Ravi'),
    ('register', 'Meena'),
    ('emergency', 'Kiran'),
    ('next',),
    ('cancel', 'Meena'),
    ('next',)
]
```

## Sample Output

```text
served = ['Kiran', 'Ravi']
waiting = []
```

## Why a List?

A list preserves insertion order and supports fast appends. It is a good fit
for a small queue, but `pop(0)` and `insert(0, ...)` are both **O(n)** because
every remaining element shifts by one slot. For a high-volume queue,
`collections.deque` gives **O(1)** `append()` and `popleft()`.

## Concepts Used

- Lists and list operations
- Queue behaviour with lists
- `append()`, `insert()`, `remove()`, `pop(0)`
- Tuple unpacking for commands
- Time complexity awareness

## How to Run

```bash
uv run python -m hospital_opd_queue.queue_manager
```

## Learning Outcome

Learned to model queue behaviour with Python lists and to recognise why
`pop(0)` is O(n), which is exactly why `deque` exists for real queue workloads.
