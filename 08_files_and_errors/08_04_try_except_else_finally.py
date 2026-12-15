r"""Python Zero-to-Practice | 08 Files & errors | Lesson 04: try / except / else / finally

else runs only when the try block completes without an exception. finally runs
whether an exception occurred or not, making it useful for cleanup actions.

Run:  python 08_04_try_except_else_finally.py

Expected output:
    Result: 4.0
    Calculation finished
"""

try:  # Start code that may raise an exception
    result = 12 / 3  # Assign a value to result
except ZeroDivisionError:  # Handle the specified exception
    print("Cannot divide by zero")  # Display this value in the output
else:  # Handle the remaining case
    print("Result:", result)  # Display this value in the output
finally:  # Always run this cleanup block
    print("Calculation finished")  # Display this value in the output
