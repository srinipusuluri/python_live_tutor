r"""Python Zero-to-Practice | 12F Design patterns | Lesson 09: Command

Command is a behavioral pattern that turns an action into an object, so it can
be stored, queued or undone.

Run:  python 12F_09_command.py

Expected output:
    ['Hello', 'World']
    ['Hello']
"""

class AddText:                          # one action, with its own undo
    def __init__(self, doc, text):
        self.doc, self.text = doc, text

    def execute(self):
        self.doc.append(self.text)

    def undo(self):
        self.doc.pop()

document, history = [], []
for word in ["Hello", "World"]:
    command = AddText(document, word)
    command.execute()
    history.append(command)             # remember it for undo

print(document)
history.pop().undo()                    # undo the last action
print(document)
