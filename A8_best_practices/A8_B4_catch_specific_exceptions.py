r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B4: B4. Catch specific exceptions

✅ Best practice: catch the narrowest exception you can handle (ValueError,
KeyError, FileNotFoundError) and keep the try block small.  ❌ Avoid a bare
except: or except Exception: that hides real bugs. If you cannot fix the
problem, let it propagate or log it and re-raise.

Run:  python A8_B4_catch_specific_exceptions.py

Expected output:
    42
    'forty' is not a whole number
    None
    language: en
"""

def parse_age(text):
    try:
        age = int(text)                 # only the risky line is inside try
    except ValueError:
        print(f"'{text}' is not a whole number")
        return None
    else:
        return age                      # runs only when no error happened

print(parse_age("42"))
print(parse_age("forty"))

settings = {"theme": "dark"}
try:
    language = settings["language"]
except KeyError:
    language = "en"                     # a clear, expected fallback
print("language:", language)
