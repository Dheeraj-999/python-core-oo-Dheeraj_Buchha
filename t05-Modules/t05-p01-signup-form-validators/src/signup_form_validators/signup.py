"""Signup orchestration built from the shared validation functions."""

from .validators import is_strong_password, is_valid_email


def signup(email: str, password: str) -> dict[str, bool | list[str]]:
    """Validate signup fields and return status with ordered error codes."""
    errors: list[str] = []

    if not is_valid_email(email):
        errors.append("invalid_email")
    if not is_strong_password(password):
        errors.append("weak_password")

    return {"ok": not errors, "errors": errors}
