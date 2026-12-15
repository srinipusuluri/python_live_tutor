r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 04: Encapsulation (advanced)

Encapsulation protects an object's data. A single underscore marks something
internal; a double underscore triggers name mangling to make accidental access
harder.

Run:  python 12D_04_encapsulation_advanced.py

Expected output:
    150
    Cannot read __balance directly
    150
"""

class BankAccount:                           # class that protects its balance
    def __init__(self, balance):             # runs when an account is created
        self.__balance = balance             # double underscore: private-style

    def deposit(self, amount):               # the safe way to add money
        if amount <= 0:                      # reject zero or negative amounts
            raise ValueError("Deposit must be positive")  # stop with an error message
        self.__balance += amount             # update the hidden balance

    def balance(self):                       # the safe way to read the balance
        return self.__balance                # return the hidden value

acct = BankAccount(100)                      # open an account with 100
acct.deposit(50)                             # add 50 through the method
print(acct.balance())                        # prints 150
try:                                         # try something that will fail
    print(acct.__balance)                    # outside code can't use this name
except AttributeError:                       # Python raises AttributeError
    print("Cannot read __balance directly")  # so we print a friendly message
print(acct._BankAccount__balance)            # mangled name (avoid in real code)
