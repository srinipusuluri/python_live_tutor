r"""Python Zero-to-Practice | 12B Advanced strings & formatting | Lesson 04: Multiline Strings

Triple quotes let a string span several lines and keep the line breaks. They
are often used for messages, SQL and docstrings.

Run:  python 12B_04_multiline_strings.py

Expected output:
    Hello team,
    The report is ready.
    Thanks!
    3 lines
    SELECT name, score
    FROM students
    WHERE score > 80
"""

message = """Hello team,
The report is ready.
Thanks!"""
print(message)
print(len(message.splitlines()), "lines")

query = """
SELECT name, score
FROM students
WHERE score > 80
""".strip()
print(query)
