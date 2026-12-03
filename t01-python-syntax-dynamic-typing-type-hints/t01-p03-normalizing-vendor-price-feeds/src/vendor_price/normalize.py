
"""
Problem 1.3: Normalizing Vendor Price Feeds

Accept integer, float, string or None.
Convert valid prices into Decimal with 2 decimal places.
Return None when input is None.
Raise TypeError for unsupported data types.
"""

# Import Decimal for accurate monetary calculations
from decimal import Decimal

# Define a function to normalize vendor prices
def normalize_price(value: int | float | str | None) -> Decimal | None:

    # If the value is None, return None
    if value is None:
        return None

    # Check whether the value is an integer or float
    elif isinstance(value, (int, float)):

        # Convert to string first to avoid float precision issues
        price = Decimal(str(value))

    # Check whether the value is a string
    elif isinstance(value, str):

        # Remove extra spaces and commas
        cleaned_value = value.strip().replace(",", "")

        # Convert cleaned string into Decimal
        price = Decimal(cleaned_value)

    else:
        # Reject unsupported data types
        raise TypeError("Unsupported price data type")

    # Round and normalize the price to two decimal places
    return price.quantize(Decimal("0.01"))


# Sample vendor prices
vendor_prices = [499, 499.5, "1,299.00", " 79 ", None]

# Normalize every vendor price
normalized_prices = [
    normalize_price(price) for price in vendor_prices
]

# Display normalized prices
print(normalized_prices)
