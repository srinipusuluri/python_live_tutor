r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 05: *args

*args collects any number of extra positional arguments into a tuple, so a
function can accept a flexible number of inputs.

Run:  python 12C_05_args.py

Expected output:
    Received: (1, 2, 3)
    6
    Received: ()
    0
    [INFO] Server started
    Received: (4, 5, 6)
    15
"""

def total(*numbers):
    print("Received:", numbers)
    return sum(numbers)

print(total(1, 2, 3))
print(total())

def log(level, *messages):
    print(f"[{level}]", " ".join(messages))

log("INFO", "Server", "started")

values = [4, 5, 6]
print(total(*values))       # the star also unpacks a list into arguments
