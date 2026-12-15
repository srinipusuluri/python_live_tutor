r"""Python Zero-to-Practice | 12A Advanced functions & expressions | Lesson 10: Nested Functions

A function can be defined inside another function. The inner function is
private to the outer one and can use its variables.

Run:  python 12A_10_nested_functions.py

Expected output:
    Pen        1.50
    Book      12.00
    Tax        1.35
"""

def format_receipt(items, tax_rate):
    def line(name, price):                 # helper only used here
        return f"{name:<8}{price:>7.2f}"

    lines = [line(n, p) for n, p in items]
    subtotal = sum(p for _, p in items)
    lines.append(line("Tax", subtotal * tax_rate))
    return "\n".join(lines)

print(format_receipt([("Pen", 1.5), ("Book", 12.0)], 0.1))
