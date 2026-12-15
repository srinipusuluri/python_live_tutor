r"""Python Zero-to-Practice | 12E Advanced execution & architecture | Lesson 11: Dependency Injection

Dependency injection means giving a class the objects it needs instead of
creating them inside. It makes code flexible and easy to test, because you can
pass in a fake version.

Run:  python 12E_11_dependency_injection.py

Expected output:
    Email to ana@example.com: Order confirmed
    [test] ana@example.com: Order confirmed
"""

class EmailSender:
    def send(self, to, text):
        return f"Email to {to}: {text}"

class FakeSender:                             # for testing
    def send(self, to, text):
        return f"[test] {to}: {text}"

class OrderService:
    def __init__(self, sender):               # dependency is injected
        self.sender = sender
    def place_order(self, user):
        return self.sender.send(user, "Order confirmed")

print(OrderService(EmailSender()).place_order("ana@example.com"))
print(OrderService(FakeSender()).place_order("ana@example.com"))
