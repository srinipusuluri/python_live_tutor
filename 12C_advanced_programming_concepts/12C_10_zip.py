r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 10: Zip

zip() pairs up items from several iterables position by position. It stops at
the shortest one.

Run:  python 12C_10_zip.py

Expected output:
    Ana 91
    Bo 78
    Cy 85
    {'Ana': 91, 'Bo': 78, 'Cy': 85}
    ('a', 'b') (1, 2)
"""

names = ["Ana", "Bo", "Cy"]
scores = [91, 78, 85]

for name, score in zip(names, scores):
    print(name, score)

print(dict(zip(names, scores)))

pairs = [("a", 1), ("b", 2)]
letters, numbers = zip(*pairs)      # unzip
print(letters, numbers)
