r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 01: Exception Handling

Custom exceptions give errors meaningful names. Use raise to signal a problem,
try/except to handle it, and finally for cleanup that must always happen.

Run:  python 12E_01_exception_handling.py

Expected output:
    70
    Blocked: Need 50 more
    Transaction finished
    Bad number: invalid literal for int() with base 10: 'abc'
"""

class InsufficientFundsError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(f"Need {amount - balance} more")
    return balance - amount

try:
    print(withdraw(100, 30))
    print(withdraw(100, 150))
except InsufficientFundsError as err:
    print("Blocked:", err)
finally:
    print("Transaction finished")

try:
    int("abc")
except ValueError as err:
    raise_msg = f"Bad number: {err}"
print(raise_msg)
