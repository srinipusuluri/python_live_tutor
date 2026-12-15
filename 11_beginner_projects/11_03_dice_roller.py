r"""Python Zero-to-Practice | 11 Beginner projects | Lesson 03: Dice Roller

Roll one or more virtual dice. The program asks how many dice to roll,
generates values from 1 to 6, and calculates the total.

Run:  python 11_03_dice_roller.py

Expected output:
    Example: How many dice should we roll? 3
    Dice: [2, 5, 1]
    Total: 8
"""

# PROJECT: DICE ROLLER
# random gives us the dice values
import random

# Ask how many dice, and turn the answer into a number
count = int(input("How many dice should we roll? "))
# Check that there is at least one die to roll
if count < 1:
    print("Please roll at least one die.")
else:
    # An empty list to remember every result
    rolls = []
    # Repeat once for each die
    for die in range(count):
        # A die shows a number from 1 to 6
        value = random.randint(1, 6)
        # Save this result in the list
        rolls.append(value)
    # Show each die, then add them all up with sum()
    print("Dice:", rolls)
    print("Total:", sum(rolls))
