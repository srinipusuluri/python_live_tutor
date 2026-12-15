r"""Python Zero-to-Practice | 12F Design patterns | Lesson 06: Facade

Facade is a structural pattern that offers one simple method in front of
several complicated parts.

Run:  python 12F_06_facade.py

Expected output:
    Reserved book
    Charged $20
    Shipped book
"""

class Inventory:
    def reserve(self, item):
        print(f"Reserved {item}")

class Payment:
    def charge(self, amount):
        print(f"Charged ${amount}")

class Shipping:
    def ship(self, item):
        print(f"Shipped {item}")

class OrderFacade:                      # one door into the three systems
    def place_order(self, item, amount):
        Inventory().reserve(item)
        Payment().charge(amount)
        Shipping().ship(item)

OrderFacade().place_order("book", 20)
