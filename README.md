# python-core-oo-Dheeraj_Buchha

# Topic 2 — List, Tuple, Dict and Set

Focus: choosing the right built-in collection for the job, which is the most
common design decision in everyday Python.

## Problems

| #   | Problem                                                                               | Collection Focus                  | Difficulty   |
| --- | ------------------------------------------------------------------------------------- | --------------------------------- | ------------ |
| 2.1 | [Hospital OPD Queue Manager](t02-p01-hospital-opd-queue-manager/)                     | List as a queue; `pop(0)` is O(n) | Easy         |
| 2.2 | [Delivery Route Waypoints with Tuples](t02-p02-delivery-route-waypoints-with-tuples/) | Tuple immutability and unpacking  | Easy         |
| 2.3 | [Multi-Warehouse Stock Consolidation](t02-p03-multi-warehouse-stock-consolidation/)   | Dict merging with `dict.get()`    | Intermediate |
| 2.4 | [Social Network Follow Suggestions](t02-p04-social-network-follow-suggestions/)       | Dict of sets and set difference   | Intermediate |
| 2.5 | [Card Fraud Velocity Detector](t02-p05-card-fraud-velocity-detector/)                 | Deque sliding windows and sets    | Hard         |

## Choosing a Collection

| Need                             | Collection | Why                                     |
| -------------------------------- | ---------- | --------------------------------------- |
| Ordered sequence, fast append    | `list`     | Simple and cache-friendly               |
| Fixed record or coordinate       | `tuple`    | Immutable, hashable, safe to share      |
| Key to value lookup              | `dict`     | O(1) average lookup by key              |
| Unique items and fast membership | `set`      | O(1) average membership and set algebra |
| Fast queue / sliding window      | `deque`    | O(1) append and popleft                 |

## How to Run

Each problem is an independent `uv` workspace member. Run it from its own
folder, for example:

```bash
cd t02-p01-hospital-opd-queue-manager
uv run python -m hospital_opd_queue.queue_manager
```

## Learning Outcomes

- Pick a collection based on the operations the problem performs most often.
- Understand the complexity cost of list front operations and the `deque` fix.
- Use tuples for immutable domain values.
- Merge dictionaries safely and report low-stock items.
- Model a small graph with a dict of sets.
- Implement sliding-window fraud rules with per-card state.
