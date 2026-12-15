r"""Python Zero-to-Practice | 12C Advanced programming concepts | Lesson 06: **kwargs

**kwargs collects extra keyword arguments into a dictionary. It lets functions
accept optional named settings and pass them on.

Run:  python 12C_06_kwargs.py

Expected output:
    {'name': 'Maya', 'age': 16, 'city': 'Dallas'}
    Connecting to example.com with {'timeout': 5, 'ssl': True}
"""

def build_profile(name, **details):
    profile = {"name": name}
    profile.update(details)
    return profile

print(build_profile("Maya", age=16, city="Dallas"))

def connect(host, **options):
    print("Connecting to", host, "with", options)

settings = {"timeout": 5, "ssl": True}
connect("example.com", **settings)     # ** unpacks a dict into keyword arguments
