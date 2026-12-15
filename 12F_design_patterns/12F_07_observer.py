r"""Python Zero-to-Practice | 12F Design patterns | Lesson 07: Observer

Observer is a behavioral pattern where subscribers are told automatically when
something happens to the object they watch.

Run:  python 12F_07_observer.py

Expected output:
    Maya got: Python patterns
    Arun got: Python patterns
"""

class Channel:                          # the subject being watched
    def __init__(self):
        self.subscribers = []

    def subscribe(self, callback):
        self.subscribers.append(callback)

    def publish(self, video):
        for notify in self.subscribers: # tell everyone who signed up
            notify(video)

channel = Channel()
channel.subscribe(lambda v: print(f"Maya got: {v}"))
channel.subscribe(lambda v: print(f"Arun got: {v}"))
channel.publish("Python patterns")
