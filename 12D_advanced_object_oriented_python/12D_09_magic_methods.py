r"""Python Zero-to-Practice | 12D Advanced object-oriented Python | Lesson 09: Magic Methods

Magic (dunder) methods such as __init__, __str__, __add__ and __len__ let your
objects work with Python syntax and built-in functions.

Run:  python 12D_09_magic_methods.py

Expected output:
    $10.00
    Money(5.5)
    True
    3
"""

class Money:                                # class that works with operators
    def __init__(self, amount):             # runs when Money is created
        self.amount = amount                # store the amount
    def __str__(self):                      # used by print()
        return f"${self.amount:.2f}"        # readable form, 2 decimals
    def __repr__(self):                     # used by repr() for debugging
        return f"Money({self.amount})"      # developer-friendly form
    def __add__(self, other):               # runs for a + b
        return Money(self.amount + other.amount)  # return a new Money with the sum
    def __eq__(self, other):                # runs for a == b
        return self.amount == other.amount  # compare the amounts

a, b = Money(5.5), Money(4.5)               # create two Money objects
print(a + b)                                # uses __add__, then __str__
print(repr(a))                              # uses __repr__
print(a == Money(5.5))                      # uses __eq__: True

class Playlist:                             # class that works with len()
    def __init__(self, songs):              # runs when a Playlist is created
        self.songs = songs                  # store the list of songs
    def __len__(self):                      # runs for len(playlist)
        return len(self.songs)              # count the songs

print(len(Playlist(["a", "b", "c"])))       # prints 3
