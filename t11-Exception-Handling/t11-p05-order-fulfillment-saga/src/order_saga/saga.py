"""A small saga runner that rolls back completed steps after a failure."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Compensation:
    """The undo action for one completed step."""

    name: str
    run: Callable[[], None]


# A step's compensation is registered by the step name. This keeps each
# step a simple (name, action) pair while still linking it to an undo.
COMPENSATIONS: dict[str, Compensation] = {}


def register_compensation(step_name: str, compensation: Compensation) -> None:
    """Pair a step name with the action that undoes it."""
    COMPENSATIONS[step_name] = compensation


def run_saga(steps: list[tuple[str, Callable[[], None]]]) -> list[str]:
    """Run steps in order and compensate completed ones when one fails."""
    log: list[str] = []
    completed: list[str] = []

    for name, action in steps:
        try:
            action()
        except Exception:  # noqa: BLE001 - any step failure triggers rollback
            # The failed step is recorded but never compensated, because it
            # did not finish and therefore has nothing to undo.
            log.append(f"{name}:FAILED")
            _rollback(completed, log)
            break
        else:
            log.append(f"{name}:ok")
            completed.append(name)

    return log


def _rollback(completed: list[str], log: list[str]) -> None:
    """Run compensations in reverse order, logging every result."""
    for name in reversed(completed):
        compensation = COMPENSATIONS.get(name)
        if compensation is None:
            # Steps without a registered compensation need no clean-up.
            continue
        try:
            compensation.run()
        except Exception:  # noqa: BLE001 - one failed undo must not stop the rest
            # One failed compensation must not stop the remaining undo work.
            log.append(f"{compensation.name}:FAILED")
        else:
            log.append(f"{compensation.name}:ok")
