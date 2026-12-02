
"""
Problem 1.5: Webhook Payload Validator

Define a TypedDict for payment events.
Validate incoming dictionary data using type hints.
Return all validation errors.
"""

# Import required typing tools
from typing import (
    TypedDict,
    Literal,
    NotRequired,
    get_type_hints,
    get_origin,
    get_args
)


# Define the expected structure of a payment event
class PaymentEvent(TypedDict):

    event_id: str
    amount: int
    currency: Literal["INR", "USD"]

    # Metadata is optional
    metadata: NotRequired[dict[str, str]]


# Function to find the actual type name
def get_type_name(value):

    return type(value).__name__


# Function to validate an individual value
def check_value(value, expected_type, field_name):

    # Get the original type
    origin = get_origin(expected_type)

    # Get the arguments inside the type
    args = get_args(expected_type)

    # Handle Literal values
    if origin is Literal:

        if value not in args:
            allowed = ", ".join(str(item) for item in args)

            return [
                f"{field_name}: expected one of {allowed}, got {value}"
            ]

        return []

    # Handle dictionary types
    if origin is dict:

        # Check whether the value is a dictionary
        if not isinstance(value, dict):
            return [
                f"{field_name}: expected dict, got {get_type_name(value)}"
            ]

        errors = []

        # Extract expected key and value types
        key_type, value_type = args

        # Validate every dictionary entry
        for key, item in value.items():

            errors.extend(
                check_value(key, key_type, f"{field_name} key")
            )

            errors.extend(
                check_value(item, value_type, f"{field_name}.{key}")
            )

        return errors

    # Handle normal data types
    if not isinstance(value, expected_type):

        return [
            f"{field_name}: expected {expected_type.__name__}, "
            f"got {get_type_name(value)}"
        ]

    # No errors found
    return []


# Main validation function
def validate(payload: dict, schema: type) -> list[str]:

    # Retrieve type hints from the TypedDict schema
    hints = get_type_hints(schema, include_extras=True)

    # Store all validation errors
    errors = []

    # Get required fields
    required_fields = schema.__required_keys__

    # Check every field defined in the schema
    for field, expected_type in hints.items():

        # Check whether a required field is missing
        if field not in payload:

            if field in required_fields:
                errors.append(f"{field}: missing required field")

            continue

        # Get the original type of the field
        origin = get_origin(expected_type)

        # Unwrap NotRequired for optional fields
        if origin is NotRequired:
            expected_type = get_args(expected_type)[0]

        # Validate the field value
        errors.extend(
            check_value(payload[field], expected_type, field)
        )

    # Return all errors
    return errors


# Sample payment payload with incorrect values
payment_data = {
    "event_id": 123,
    "amount": "500",
    "currency": "EUR"
}

# Validate payment data using PaymentEvent schema
validation_errors = validate(payment_data, PaymentEvent)

# Display all validation errors
print(validation_errors)
