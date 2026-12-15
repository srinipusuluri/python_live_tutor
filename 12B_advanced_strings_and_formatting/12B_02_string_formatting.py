r"""Python Zero-to-Practice | 12B Advanced strings & formatting | Lesson 02: String Formatting

str.format() fills {} placeholders with values. It supports positions, names
and format specs, and works in all Python 3 versions.

Run:  python 12B_02_string_formatting.py

Expected output:
    Maya scored 92
    A before B
    Leo is 15
      87.5%
    Dear Sam, your order 1042 has shipped.
"""

print("{} scored {}".format("Maya", 92))
print("{1} before {0}".format("B", "A"))              # positions
print("{name} is {age}".format(name="Leo", age=15))    # names
print("{:>6.1f}%".format(87.456))                      # width + precision

template = "Dear {user}, your order {order_id} has shipped."
print(template.format(user="Sam", order_id=1042))
