r"""Python Zero-to-Practice | 11 Beginner projects | Lesson 07: Unit Converter

Convert distances between kilometers and miles. The program asks for a value
and a direction, then uses a function and a conversion factor to calculate the
result.

Run:  python 11_07_unit_converter.py

Expected output:
    Example: Enter distance: 5
    Convert to (km or mi): km
    Converted distance: 3.11 miles
"""

# PROJECT: UNIT CONVERTER
# A function that converts a distance in the direction you choose
def convert_distance(value, direction):
    if direction == "km":
        return value * 0.621371  # kilometers to miles
    elif direction == "mi":
        return value / 0.621371  # miles to kilometers
    # Return None (meaning no result) for any other direction
    else:
        return None

# Read the distance as a decimal number
value = float(input("Enter distance: "))
# Tidy the answer so that ' KM ' also counts as 'km'
direction = input("Convert to (km or mi): ").strip().lower()
# Call the function and keep its answer
result = convert_distance(value, direction)

# No result means the direction was not km or mi
if result is None:
    print("Choose km or mi.")
else:
    # Choose the unit name that matches the answer
    unit = "miles" if direction == "km" else "kilometers"
    # round(result, 2) keeps two decimal places
    print(f"Converted distance: {round(result, 2)} {unit}")
