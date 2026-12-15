r"""Python Zero-to-Practice | 02 Input & decisions | Lesson 01: Input

input() reads text entered by a user and returns it as a string. Convert the
result with int() or float() when you need numeric calculations.

Run:  python 02_01_input.py

Expected output:
    Your name: Maya
    Your age: 16
    Hello Maya
    Next year you will be 17
"""

name = input("Your name: ")  # Ask a question; the answer is stored as a string
age_text = input("Your age: ")  # Digits typed by the user are still text
age = int(age_text)  # Convert the text to a whole number
print("Hello", name)  # Greet the user
print("Next year you will be", age + 1)  # Math works because age is an int
