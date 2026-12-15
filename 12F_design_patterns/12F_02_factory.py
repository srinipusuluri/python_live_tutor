r"""Python Zero-to-Practice | 12F Design patterns | Lesson 02: Factory

Factory is a creational pattern where one function or method decides which
class to create, so callers do not need to know the class names.

Run:  python 12F_02_factory.py

Expected output:
    Email: Class starts at 5
    SMS: Class starts at 5
"""

class Email:
    def send(self, text):
        return f"Email: {text}"

class SMS:
    def send(self, text):
        return f"SMS: {text}"

def create_notifier(kind):              # the factory chooses the class
    choices = {"email": Email, "sms": SMS}
    if kind not in choices:
        raise ValueError(f"Unknown notifier: {kind}")
    return choices[kind]()

for kind in ["email", "sms"]:
    print(create_notifier(kind).send("Class starts at 5"))
