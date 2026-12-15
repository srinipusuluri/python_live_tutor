r"""Python Zero-to-Practice | 11 Beginner projects | Lesson 06: Countdown Timer

Build a simple countdown that starts from a number of seconds and counts down
to zero. The time module pauses briefly between updates.

Run:  python 11_06_countdown_timer.py

Expected output:
    Example: Countdown from how many seconds? 3
    3
    2
    1
    Time is up!
"""

# PROJECT: COUNTDOWN TIMER
# time lets the program pause
import time

# Ask where the countdown should start
seconds = int(input("Countdown from how many seconds? "))
# A countdown cannot start below zero
if seconds < 0:
    print("Enter zero or a positive number.")
else:
    # Repeat while there is still time left
    while seconds > 0:
        # Show the number of seconds remaining
        print(seconds)
        # Wait for one second
        time.sleep(1)
        # Take 1 away, so the loop will eventually stop
        seconds -= 1
    # This runs after the loop has finished
    print("Time is up!")
