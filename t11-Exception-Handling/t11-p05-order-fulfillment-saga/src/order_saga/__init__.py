"""Run the order fulfillment saga sample."""

from .saga import Compensation, register_compensation, run_saga

__all__ = ["Compensation", "main", "register_compensation", "run_saga"]


def ok() -> None:
    """Simulate a step that succeeds."""


def fail() -> None:
    """Simulate a step that fails."""
    raise RuntimeError("simulated shipment failure")


def main() -> None:
    """Fulfill an order where shipment creation fails at the end."""
    # Each completed step has an undo action registered by its name.
    register_compensation("reserve_stock", Compensation("release_stock", ok))
    register_compensation("charge_card", Compensation("refund", ok))

    steps = [
        ("reserve_stock", ok),
        ("charge_card", ok),
        ("create_shipment", fail),
    ]

    print(run_saga(steps))


if __name__ == "__main__":
    main()
