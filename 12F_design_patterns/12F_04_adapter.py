r"""Python Zero-to-Practice | 12F Design patterns | Lesson 04: Adapter

Adapter is a structural pattern that lets an object with the wrong interface
work with your code by wrapping it.

Run:  python 12F_04_adapter.py

Expected output:
    Temperature: 77.0 F
"""

class CelsiusSensor:                    # existing class we cannot change
    def read_celsius(self):
        return 25.0

class FahrenheitAdapter:                # gives it the method our code expects
    def __init__(self, sensor):
        self.sensor = sensor

    def read_fahrenheit(self):
        return self.sensor.read_celsius() * 9 / 5 + 32

def show(device):                       # our code only understands Fahrenheit
    print(f"Temperature: {device.read_fahrenheit()} F")

show(FahrenheitAdapter(CelsiusSensor()))
