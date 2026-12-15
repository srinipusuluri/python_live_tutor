r"""Python Zero-to-Practice | A7 Interview Q&A: Real scenarios | Lesson R7: R7. Validate user input

❓ Interview question: How do you validate user input such as emails and phone
numbers?  ✅ Answer: Use regular expressions for the basic format, normalize
the data (lowercase email, digits only for phone) and raise a clear custom
exception when it is invalid. Real systems also confirm emails by sending a
message, because a regex only checks the shape.

Run:  python A7_R7_validate_user_input.py

Expected output:
    {'email': 'ana@example.com', 'phone': '2145550199'}
    Rejected: Invalid email: bad-email
    Rejected: Phone must have 10 digits: 555
"""

import re

class ValidationError(Exception):
    pass

def validate_user(email, phone):
    if not re.fullmatch(r"[\w.+-]+@[\w-]+\.[\w.]+", email):
        raise ValidationError(f"Invalid email: {email}")
    digits = re.sub(r"\D", "", phone)
    if len(digits) != 10:
        raise ValidationError(f"Phone must have 10 digits: {phone}")
    return {"email": email.lower(), "phone": digits}

samples = [("Ana@Example.com", "(214) 555-0199"), ("bad-email", "2145550199"), ("a@b.co", "555")]
for email, phone in samples:
    try:
        print(validate_user(email, phone))
    except ValidationError as err:
        print("Rejected:", err)
