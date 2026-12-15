r"""Python Zero-to-Practice | 11 Beginner projects | Lesson 04: Rock Paper Scissors

Play the classic game against the computer. The computer makes a random
choice; your choice is compared with it to decide whether you win, lose, or
tie.

Run:  python 11_04_rock_paper_scissors.py

Expected output:
    Example: Choose rock, paper, or scissors: rock
    Computer chose: scissors
    You win!
"""

# PROJECT: ROCK PAPER SCISSORS
# random lets the computer make its own choice
import random

# The only three moves allowed
choices = ["rock", "paper", "scissors"]
# strip() removes extra spaces and lower() ignores capital letters
player = input("Choose rock, paper, or scissors: ").strip().lower()
# The computer picks one item from the list
computer = random.choice(choices)
print("Computer chose:", computer)

# First reject anything that is not a valid move
if player not in choices:
    print("Please choose rock, paper, or scissors.")
# Same move on both sides is a tie
elif player == computer:
    print("It's a tie!")
# These are the three ways the player can beat the computer
elif ((player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper")):
    print("You win!")
# Every other case means the computer wins
else:
    print("Computer wins!")
