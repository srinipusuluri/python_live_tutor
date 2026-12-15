r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 08: Type Hinting

Type hints document what types a function expects and returns. Python does not
enforce them at run time, but editors and tools such as mypy use them to catch
bugs early.

Run:  python 12E_08_type_hinting.py

Expected output:
    90.0
    None
    {'scores': list[int], 'return': <class 'float'>}
    five
"""

def average(scores: list[int]) -> float:
    return sum(scores) / len(scores)

def find_user(users: dict[str, int], name: str) -> int | None:
    return users.get(name)

print(average([80, 90, 100]))
print(find_user({"ana": 1}, "bob"))

print(average.__annotations__)

total: int = 5
total = "five"          # allowed at run time; a type checker would warn
print(total)
