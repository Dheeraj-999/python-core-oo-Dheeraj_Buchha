"""Run the sample parking lot scenario."""

from .lot import InvalidTicketError, LotFullError, ParkingError, ParkingLot

__all__ = [
    "InvalidTicketError",
    "LotFullError",
    "ParkingError",
    "ParkingLot",
    "main",
]


def main() -> None:
    """Park cars, handle a full lot, and collect a fee."""
    lot = ParkingLot(2)
    print(lot.park("TN01AB1234"))
    print(lot.park("TN02CD5678"))

    try:
        lot.park("TN03EF9999")
    except LotFullError as error:
        print(f"LotFullError: {error}")

    print(lot.leave(1, hours=3))
    print(lot.available_slots)


if __name__ == "__main__":
    main()
