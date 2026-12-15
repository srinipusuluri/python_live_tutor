r"""Python Zero-to-Practice | 11 Beginner projects | Lesson 05: Simple Calculator

Create a calculator that accepts two numbers and an operator. A function
performs the selected operation and handles division by zero safely.

Run:  python 11_05_simple_calculator.py

Expected output:
    Example: First number: 12
    Operator (+, -, *, /): *
    Second number: 3
    Result: 36.0
"""

# PROJECT: SIMPLE CALCULATOR
# A function: give it two numbers and an operator, get an answer back
def calculate(first, operator, second):
    # Check which operator was typed and do that calculation
    if operator == "+":
        return first + second
    elif operator == "-":
        return first - second
    elif operator == "*":
        return first * second
    elif operator == "/":
        # Dividing by zero causes an error, so check for it first
        if second == 0:
            return "Cannot divide by zero."
        return first / second
    # The operator was not one of + - * /
    else:
        return "Unknown operator."

# float() allows decimal numbers such as 2.5
first = float(input("First number: "))
# strip() removes accidental spaces
operator = input("Operator (+, -, *, /): ").strip()
second = float(input("Second number: "))
# Call the function and show what it returns
print("Result:", calculate(first, operator, second))
