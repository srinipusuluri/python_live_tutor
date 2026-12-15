r"""Python Zero-to-Practice | 04 Functions | Lesson 02: Function parameters

Parameters are names in a function definition. Arguments are the actual values
passed when the function is called. Parameters let one function work with
different inputs.

Run:  python 04_02_function_parameters.py

Expected output:
    Hello, Maya!
    Welcome, Arun!
"""

def greet(name, greeting="Hello"):  # Define a reusable function or method
    print(f"{greeting}, {name}!")  # Display this value in the output

greet("Maya")  # Execute this statement as part of the example
greet("Arun", greeting="Welcome")  # Assign a value to greet("Arun", greeting
