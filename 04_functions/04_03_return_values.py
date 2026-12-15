r"""Python Zero-to-Practice | 04 Functions | Lesson 03: return values

return sends a result back to the code that called the function. A function
can calculate a value without printing it. The caller can store or use the
returned result.

Run:  python 04_03_return_values.py

Expected output:
    25
    10
"""

def square(number):  # Define a reusable function or method
    return number * number  # Send this result back to the caller

result = square(5)  # Assign a value to result
print(result)  # Display this value in the output
print(square(3) + 1)  # Display this value in the output
