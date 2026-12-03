"""
Problem 2.4: Social Network Follow Suggestions

Suggest accounts the user does not follow yet, ranked by how many of the
user's followees follow each candidate.

The graph is stored as a dict of sets:
- dict: O(1) average lookup from an account to its followees
- set: O(1) membership checks and built-in set difference for exclusions
"""

from __future__ import annotations


def suggest_follows(follows: dict[str, set[str]], user: str) -> list[tuple[str, int]]:
    """Return follow suggestions ranked by mutual followee count."""
    user_followees = follows.get(user, set())
    scores: dict[str, int] = {}

    for followee in user_followees:
        # Set difference removes people the user already follows and the user,
        # leaving only genuinely new candidate accounts.
        candidates = follows.get(followee, set()) - user_followees - {user}

        for candidate in candidates:
            # Count how many different followees lead to this candidate.
            scores[candidate] = scores.get(candidate, 0) + 1

    # Rank by score descending, then by name ascending for deterministic output.
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    follows = {
        "asha": {"ravi", "meena", "kiran"},
        "ravi": {"meena", "john"},
        "meena": {"john", "kiran", "priya"},
        "kiran": {"asha"},
    }
    user = "asha"

    print(suggest_follows(follows, user))
