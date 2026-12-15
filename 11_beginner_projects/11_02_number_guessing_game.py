r"""Python Zero-to-Practice | 11 Beginner projects | Lesson 02: Number Guessing Game

The computer chooses a secret number. The player repeatedly guesses until the
answer is correct. The program gives higher/lower hints and counts attempts.

Run:  python 11_02_number_guessing_game.py

Expected output:
    Example interaction: I picked a number from 1 to 20.
    Your guess: 10
    Too low. Try again!
    Your guess: 15
    Correct! You needed 2 attempt(s).
"""

# PROJECT: NUMBER GUESSING GAME
# random lets the computer pick a number
import random

# Pick a whole number from 1 to 20 (both ends included)
secret_number = random.randint(1, 20)
# Count how many guesses the player makes
attempts = 0
print("I picked a number from 1 to 20.")

# Keep asking until the player guesses correctly
while True:
    # Read the guess and turn the text into a whole number
    guess = int(input("Your guess: "))
    # Add 1 to the guess count
    attempts += 1
    # Compare the guess with the secret number and give a hint
    if guess < secret_number:
        print("Too low. Try again!")
    elif guess > secret_number:
        print("Too high. Try again!")
    # Not lower and not higher, so the guess is correct
    else:
        print(f"Correct! You needed {attempts} attempt(s).")
        # break leaves the loop, which ends the game
        break
