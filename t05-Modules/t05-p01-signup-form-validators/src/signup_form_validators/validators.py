"""Shared email and password validation rules."""

import re


def is_valid_email(text: str) -> bool:
    """Return whether text has a basic local-part@domain.tld shape."""
    return re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", text) is not None


def is_strong_password(text: str) -> bool:
    """Require eight characters, uppercase, digit, and a non-alphanumeric."""
    # Keep the requirements explicit so each condition is easy to review.
    # The checks intentionally describe strength rather than enforcing a
    # particular password alphabet or rejecting otherwise valid characters.
    return (
        len(text) >= 8
        and any(character.isupper() for character in text)
        and any(character.isdigit() for character in text)
        and any(not character.isalnum() for character in text)
    )
