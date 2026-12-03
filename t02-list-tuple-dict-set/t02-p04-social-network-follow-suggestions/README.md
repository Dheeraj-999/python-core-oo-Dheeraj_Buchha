# Social Network Follow Suggestions

## Problem Description

Suggest accounts a user does not follow yet by examining who the user's
followees follow. Rank suggestions by how many of the user's followees follow
them, and exclude the user from the results.

## Industry Scenario

This is the simplest form of a "people you may know" recommendation graph.
The same graph traversal powers connection suggestions, mutual-friend counts
and influence scoring in social products.

## Algorithm

1. Look up the user's followees in the `follows` dictionary.
2. For each followee, take their followees as a set.
3. Subtract the user's existing followees and the user themself.
4. Increment a score for every remaining candidate.
5. Sort by score descending, then name ascending for deterministic output.

## Sample Input

```python
follows = {
    'asha': {'ravi', 'meena', 'kiran'},
    'ravi': {'meena', 'john'},
    'meena': {'john', 'kiran', 'priya'},
    'kiran': {'asha'},
}
user = 'asha'
```

## Sample Output

```text
[('john', 2), ('priya', 1)]
```

## Why a Dict of Sets?

The dict gives an **O(1)** average lookup from an account to its followees.
Each followee collection is a set, so membership tests and set difference are
**O(1)** on average as well. That makes the traversal proportional to the
number of edges explored, not to repeated list scans.

## Concepts Used

- Dictionaries of sets
- Set difference and membership checks
- Counting with dictionaries
- Sorting by score with a tuple key
- Graph-like recommendation logic

## How to Run

```bash
uv run python -m follow_suggestions.suggestions
```

## Learning Outcome

Learned to use set operations and graph-like thinking to build simple
recommendation logic that excludes existing connections and ranks by mutual
followee count.
