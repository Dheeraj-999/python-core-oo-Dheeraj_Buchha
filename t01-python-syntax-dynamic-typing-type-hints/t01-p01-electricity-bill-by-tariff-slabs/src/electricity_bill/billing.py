
"""
Problem 1.1: Electricity Bill by Tariff Slabs

Calculate the electricity bill based on units consumed.
First 100 units are free.
Next 100 units cost Rs. 2.50 per unit.
Above 200 units cost Rs. 4.00 per unit.
Fixed monthly charge is Rs. 50.
"""

# Take electricity units from the user
units = int(input("Units consumed: "))

# Check whether the entered units are negative
if units < 0:
    print("Invalid input! Units cannot be negative.")

else:
    # Calculate energy charge based on tariff slabs

    if units <= 100:
        energy_charge = 0

    elif units <= 200:
        energy_charge = (units - 100) * 2.50

    else:
        # First 100 units are free.
        # Next 100 units cost Rs. 2.50 each.
        # Remaining units cost Rs. 4.00 each.
        energy_charge = (100 * 2.50) + ((units - 200) * 4.00)

    # Add fixed monthly charge
    fixed_charge = 50

    # Calculate total payable amount
    total = energy_charge + fixed_charge

    # Display the formatted electricity bill
    print(f"Units: {units}")
    print(f"Energy charge: {energy_charge:.2f}")
    print(f"Fixed charge: {fixed_charge:.2f}")
    print(f"Total payable: {total:.2f}")
