r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B2: B2. Type hints and docstrings

✅ Best practice: add type hints and a short docstring to every public
function. Hints tell readers and tools (mypy, your editor) what goes in and
out; the docstring says what the function is for.  Python does not enforce
hints at run time, but they catch many bugs before the code runs.

Run:  python A8_B2_type_hints_and_docstrings.py

Expected output:
    18.0
    Ben
    None
    Return the average of a non-empty list of numbers.
"""

def average(numbers: list[float]) -> float:
    """Return the average of a non-empty list of numbers.

    Raises ValueError if the list is empty.
    """
    if not numbers:
        raise ValueError("numbers must not be empty")
    return sum(numbers) / len(numbers)

def find_user(user_id: int, users: dict[int, str]) -> str | None:
    """Return the user name, or None if the id is unknown."""
    return users.get(user_id)

print(average([4, 8, 15, 16, 23, 42]))
print(find_user(2, {1: "Asha", 2: "Ben"}))
print(find_user(9, {1: "Asha", 2: "Ben"}))
print(average.__doc__.splitlines()[0])
