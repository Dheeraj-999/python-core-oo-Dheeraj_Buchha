"""Run the consistent API error sample."""

from .errors import (
    AppError,
    ServiceUnavailable,
    UserNotFound,
    fetch_orders,
    to_response,
)

__all__ = [
    "AppError",
    "ServiceUnavailable",
    "UserNotFound",
    "fetch_orders",
    "main",
    "to_response",
]


def main() -> None:
    """Render a known error, a wrapped timeout and an unknown exception."""
    print(to_response(UserNotFound(42)))

    try:
        fetch_orders()
    except ServiceUnavailable as error:
        # The response shows the public message only, never the timeout.
        print(to_response(error))

    print(to_response(ValueError("db password is x")))


if __name__ == "__main__":
    main()
