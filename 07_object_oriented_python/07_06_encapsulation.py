r"""Python Zero-to-Practice | 07 Object-oriented Python | Lesson 06: Encapsulation

Encapsulation keeps data and the methods that operate on it together. Python
uses naming conventions such as _name for internal use and name mangling with
__name; it does not enforce strict private access like some languages.

Run:  python 07_06_encapsulation.py

Expected output:
    150
"""

class BankAccount:  # Define a class (a blueprint for objects)
    def __init__(self, balance):  # Define a reusable function or method
        self._balance = balance  # Internal-use convention

    def deposit(self, amount):  # Define a reusable function or method
        if amount > 0:  # Check a condition; run the indented block when true
            self._balance += amount  # Update the existing variable value

    def get_balance(self):  # Define a reusable function or method
        return self._balance  # Send this result back to the caller

account = BankAccount(100)  # Assign a value to account
account.deposit(50)  # Call this method to perform the operation
print(account.get_balance())  # Display this value in the output
