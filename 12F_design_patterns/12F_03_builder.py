r"""Python Zero-to-Practice | 12F Design patterns | Lesson 03: Builder

Builder is a creational pattern that builds a complex object step by step
instead of passing many arguments at once.

Run:  python 12F_03_builder.py

Expected output:
    large ['cheese', 'basil']
"""

class Pizza:
    def __init__(self):
        self.size = "medium"
        self.toppings = []

class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()

    def size(self, value):
        self.pizza.size = value
        return self                     # return self so calls can be chained

    def add(self, topping):
        self.pizza.toppings.append(topping)
        return self

    def build(self):
        return self.pizza               # hand over the finished object

pizza = PizzaBuilder().size("large").add("cheese").add("basil").build()
print(pizza.size, pizza.toppings)
