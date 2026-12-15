r"""Python Zero-to-Practice | 06 Strings & collections | Lesson 04: String methods

String methods perform common text operations. This example shows ten you will
use often: strip, upper, lower, title, replace, split, join, find, count and
startswith.

Run:  python 06_04_string_methods.py

Expected output:
    PYTHON IS FUN
    python
    Python Is Fun
    python is powerful
    ['python', 'is', 'fun']
    python-is-fun
    7
    2
    True
"""

text = "  python is fun  "
clean = text.strip()                      # 1. strip(): remove outer spaces
print(clean.upper())                      # 2. upper(): all capitals
print("PyThOn".lower())                   # 3. lower(): all small letters
print(clean.title())                      # 4. title(): capitalize each word
print(clean.replace("fun", "powerful"))   # 5. replace(): swap text
words = clean.split()                     # 6. split(): text to list
print(words)
print("-".join(words))                    # 7. join(): list to text
print(clean.find("is"))                   # 8. find(): position of text
print(clean.count("n"))                   # 9. count(): how many times
print(clean.startswith("py"))             # 10. startswith(): True or False
