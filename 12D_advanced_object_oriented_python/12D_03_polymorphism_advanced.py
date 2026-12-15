r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 03: Polymorphism (advanced)

Different classes can offer the same method name, so one piece of code works
with all of them. In Python this works by behavior (duck typing), not by type.

Run:  python 12D_03_polymorphism_advanced.py

Expected output:
    Charged 25 to card
    Sent 25 via PayPal
    Collected 25 in cash
"""

class Card:                                   # one way to pay
    def pay(self, amount):                    # same method name in every class
        return f"Charged {amount} to card"    # card's version of the message

class PayPal:                                 # another way to pay
    def pay(self, amount):                    # same name and parameters
        return f"Sent {amount} via PayPal"    # PayPal's version of the message

class Cash:                                   # a third way to pay
    def pay(self, amount):                    # same name and parameters again
        return f"Collected {amount} in cash"  # cash's version of the message

def checkout(method, amount):                 # accepts ANY object with pay()
    print(method.pay(amount))                 # the object decides what happens

for method in (Card(), PayPal(), Cash()):     # loop over three different objects
    checkout(method, 25)                      # same call, different result
