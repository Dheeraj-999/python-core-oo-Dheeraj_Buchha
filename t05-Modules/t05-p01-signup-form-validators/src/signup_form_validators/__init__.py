"""Reusable signup validation module and command-line example."""

from .signup import signup
from .validators import is_strong_password, is_valid_email


def main() -> None:
    """Print the sample signup results."""
    print(signup("asha@x.com", "Passw0rd!"))
    print(signup("asha", "abc"))


__all__ = ["is_valid_email", "is_strong_password", "signup", "main"]
