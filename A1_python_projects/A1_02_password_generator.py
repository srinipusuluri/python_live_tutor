r"""Python Zero-to-Practice | A1 Python projects | Lesson 02: 02. Password Generator

Generate secure random passwords with a configurable length. It uses the
secrets module, which is designed for security, instead of random.

Run:  python A1_02_password_generator.py

Expected output:
    Example (different every run):
    k8#Tq2!mZp5@Wr9x
    b7Hn3QdV
"""

# secrets gives hard-to-guess random choices
import secrets
# string has ready-made letters and digits
import string

# length and use_symbols have default values, so both are optional
def generate_password(length=12, use_symbols=True):
    # Stop early if the password would be too short
    if length < 4:
        raise ValueError("Use at least 4 characters")
    # Start with letters and digits
    alphabet = string.ascii_letters + string.digits
    # Add symbols only when asked
    if use_symbols:
        alphabet += "!@#$%^&*"
    # Keep trying until the password passes the check
    while True:
        # Pick one random character, length times
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        # make sure lowercase, uppercase and a digit are all present
        if (any(c.islower() for c in password)
                and any(c.isupper() for c in password)
                and any(c.isdigit() for c in password)):
            # It passed, so send it back
            return password

# Try it twice with different settings
print(generate_password(16))
print(generate_password(8, use_symbols=False))
