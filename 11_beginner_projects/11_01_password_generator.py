r"""Python Zero-to-Practice | 11 Beginner projects | Lesson 01: Password Generator

Build a password generator that creates a strong random password. This project
combines strings, loops, user input, and Python's secrets module, which is
designed for security-sensitive random choices.

Run:  python 11_01_password_generator.py

Expected output:
    Example: Password length (minimum 8): 12
    Your sample password: (12 randomly selected characters)
"""

# PROJECT: PASSWORD GENERATOR
# string has ready-made groups of letters, digits and symbols
import string
# secrets makes random choices that are hard to guess
import secrets

# Ask for the length. input() gives text, so int() turns it into a number
length = int(input("Password length (minimum 8): "))
# Short passwords are weak, so stop if the length is under 8
if length < 8:
    print("Choose at least 8 characters.")
else:
    # Join every allowed character into one long string
    characters = string.ascii_letters + string.digits + string.punctuation
    # Start with an empty password and build it up
    password = ""
    # Repeat once per character (_ means we do not need the counter)
    for _ in range(length):
        # Pick one random character and add it to the end
        password += secrets.choice(characters)
    # Show the finished password
    print("Your sample password:", password)
