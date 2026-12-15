r"""Python Zero-to-Practice | 02 Input & decisions | Lesson 02: Output

Output is information a program gives back. print() is the simplest output
tool. It can print several values, use sep and end to control spacing and line
endings, and format values with f-strings.

Run:  python 02_02_output.py

Expected output:
    Hello, Maya
    2026-12-31
    Loading... done
    Maya scored 92.5 points.
    Two decimals: 92.50
"""

name = "Maya"
score = 92.5

print("Hello,", name)  # Commas print several values with a space between them
print("2026", "12", "31", sep="-")  # sep changes what goes between values
print("Loading", end="... ")  # end replaces the usual new line
print("done")  # This continues on the same line
print(f"{name} scored {score} points.")  # f-string: variables go inside {braces}
print(f"Two decimals: {score:.2f}")  # :.2f shows 2 digits after the point
