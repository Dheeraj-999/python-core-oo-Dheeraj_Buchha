"""One error contract for every API endpoint."""

import logging

# A library logger should not print on its own. The application decides
# where these records go, keeping the sample output clean.
logger = logging.getLogger(__name__)
logger.addHandler(logging.NullHandler())


class AppError(Exception):
    """Base class for errors that are safe to show to API clients."""

    status = 500
    code = "INTERNAL"

    def to_body(self) -> dict[str, object]:
        """Render the standard error body for this exception."""
        return {"error": {"code": self.code, "message": str(self)}}


class UserNotFound(AppError):
    """The requested user does not exist."""

    status = 404
    code = "USER_NOT_FOUND"

    def __init__(self, user_id: int) -> None:
        # The parent stores the final message.
        super().__init__(f"User {user_id} not found")


class ServiceUnavailable(AppError):
    """A downstream service could not be reached."""

    status = 503
    code = "SERVICE_UNAVAILABLE"

    def __init__(self, service: str) -> None:
        super().__init__(f"{service} is unavailable")


def to_response(exc: Exception) -> tuple[int, dict[str, object]]:
    """Convert any exception into one consistent status and body."""
    if isinstance(exc, AppError):
        # Known application errors carry their own status and code.
        return exc.status, exc.to_body()

    # Unknown exceptions must never leak database text or stack details.
    return 500, {"error": {"code": "INTERNAL", "message": "Internal server error"}}


def fetch_orders() -> None:
    """Simulate a dependency timeout and wrap it as a public error."""
    try:
        raise TimeoutError("orders database timed out after 5s")
    except TimeoutError as exc:
        # Log the real cause for operators, but keep it out of the body.
        logger.error("orders dependency failed: %s", exc)
        # raise ... from exc keeps the original error as __cause__.
        raise ServiceUnavailable("orders") from exc
