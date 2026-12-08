"""Parking lot with tickets, capacity and hourly fees."""


class ParkingError(Exception):
    """Base class for parking lot errors."""


class LotFullError(ParkingError):
    """Raised when a car arrives at a full lot."""


class InvalidTicketError(ParkingError):
    """Raised when a ticket is unknown or already closed."""


class ParkingLot:
    """Track free slots and issue sequential parking tickets."""

    HOURLY_RATE = 30

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self._capacity = capacity
        self._active: dict[int, str] = {}
        self._next_ticket_id = 1

    @property
    def available_slots(self) -> int:
        """Return the number of free parking slots."""
        return self._capacity - len(self._active)

    def park(self, plate: str) -> int:
        """Reserve a slot and return the next sequential ticket ID."""
        if not plate or not plate.strip():
            raise ValueError("Plate must not be empty")
        if self.available_slots == 0:
            raise LotFullError("No free slots")
        ticket_id = self._next_ticket_id
        self._active[ticket_id] = plate.strip().upper()
        self._next_ticket_id += 1
        return ticket_id

    def leave(self, ticket_id: int, hours: int) -> int:
        """Close a ticket and return the parking fee."""
        if ticket_id not in self._active:
            raise InvalidTicketError(f"Unknown ticket: {ticket_id}")
        if hours <= 0:
            raise ValueError("Hours must be positive")
        del self._active[ticket_id]
        return hours * self.HOURLY_RATE
