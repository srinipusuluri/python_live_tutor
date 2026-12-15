r"""Python Zero-to-Practice | 12B Advanced strings & formatting | Lesson 07: String Interpolation

Interpolation means inserting dynamic values into text. Besides f-strings,
string.Template is a safe choice for user-supplied templates, and nested
braces let the format itself be dynamic.

Run:  python 12B_07_string_interpolation.py

Expected output:
    Hello Maya, you have 3 new messages
    [      3.14]
    Shopping list: tea, milk (2 items)
"""

from string import Template

t = Template("Hello $name, you have $count new messages")
print(t.substitute(name="Maya", count=3))

width, prec, value = 10, 2, 3.14159
print(f"[{value:{width}.{prec}f}]")          # dynamic width and precision

items = ["tea", "milk"]
print(f"Shopping list: {', '.join(items)} ({len(items)} items)")
