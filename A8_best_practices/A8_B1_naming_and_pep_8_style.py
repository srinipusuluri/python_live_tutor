r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B1: B1. Naming and PEP 8 style

✅ Best practice: follow PEP 8, Python's official style guide. Use snake_case
for variables and functions, PascalCase for classes, UPPER_CASE for constants,
4 spaces per indent, and names that say what the value means.  ❌ Avoid short,
cryptic names such as d, x1 or lst2. Readable code is read many more times
than it is written.

Run:  python A8_B1_naming_and_pep_8_style.py

Expected output:
    Total: 26.5
    Max attempts: 3
"""

MAX_LOGIN_ATTEMPTS = 3            # constant: UPPER_CASE

class ShoppingCart:               # class: PascalCase
    def __init__(self):
        self.items = []           # attribute: snake_case

    def add_item(self, name, unit_price, quantity=1):   # function: snake_case
        self.items.append((name, unit_price, quantity))

    def total_price(self):
        return sum(unit_price * quantity for _, unit_price, quantity in self.items)

cart = ShoppingCart()
cart.add_item("notebook", 3.50, quantity=4)
cart.add_item("pen", 1.25, quantity=10)
print("Total:", cart.total_price())
print("Max attempts:", MAX_LOGIN_ATTEMPTS)
