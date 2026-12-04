"""Configuration-driven payment provider loading."""

from importlib import import_module
from types import ModuleType

AVAILABLE_PROVIDERS = ("razorpay", "stripe")


class ProviderNotFoundError(LookupError):
    """Raised when a configured payment provider is unavailable."""


def get_provider(name: str) -> ModuleType:
    """Import and return the selected provider module on demand."""
    if name not in AVAILABLE_PROVIDERS:
        available = ", ".join(AVAILABLE_PROVIDERS)
        raise ProviderNotFoundError(
            f"{name!r} not found. Available: {available}"
        )

    # Validate against the explicit allowlist before composing an import path.
    # This keeps configuration values from selecting arbitrary modules.
    return import_module(f"{__name__}.providers.{name}")


def main() -> None:
    """Demonstrate loading and calling the configured provider."""
    provider = get_provider("razorpay")
    print(provider.charge(500))


__all__ = ["AVAILABLE_PROVIDERS", "ProviderNotFoundError", "get_provider", "main"]
