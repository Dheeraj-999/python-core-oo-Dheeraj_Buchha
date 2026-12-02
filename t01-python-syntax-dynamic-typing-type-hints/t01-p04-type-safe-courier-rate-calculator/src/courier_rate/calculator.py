
"""
Problem 1.4: Type-Safe Courier Rate Calculator

Calculate shipping cost based on service, weight and zone.
Use Literal to restrict allowed service and zone values.
Use Decimal for accurate calculations.
"""

# Import Decimal for accurate monetary calculations
from decimal import Decimal

# Import Literal to restrict accepted values
from typing import Literal


# Define the shipping cost function with type hints
def ship_cost(
    service: Literal["standard", "express"],
    weight_kg: float,
    zone: Literal["local", "national"],
    insured: bool = False
) -> Decimal:

    # Reject negative weight
    if weight_kg < 0:
        raise ValueError("Weight cannot be negative")

    # Convert weight into Decimal
    weight = Decimal(str(weight_kg))

    # Calculate cost based on service type
    if service == "standard":
        cost = Decimal("40") + (weight * Decimal("12"))

    elif service == "express":
        cost = Decimal("90") + (weight * Decimal("20"))

    else:
        raise ValueError("Invalid service type")

    # Apply national delivery multiplier
    if zone == "national":
        cost = cost * Decimal("1.5")

    elif zone != "local":
        raise ValueError("Invalid delivery zone")

    # Add 2 percent insurance charge if selected
    if insured:
        cost = cost * Decimal("1.02")

    # Return final cost with two decimal places
    return cost.quantize(Decimal("0.01"))


# Calculate courier charges
result = ship_cost("express", 2.5, "national", insured=True)

# Display shipping cost
print(result)


# Example of an invalid call:
# Uncomment the following line to check the mypy error.
# ship_cost("overnight", 2.5, "national")
