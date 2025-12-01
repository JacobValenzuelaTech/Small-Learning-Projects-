import random
from typing import List

user_wins: int = 0
computer_wins: int = 0
options: List[str] = ["rock", "paper", "scissors"]

while True:
    user_input = input("Type rock/paper/scissors or Q to quit: ").lower()
    if user_input == "q":
        break

    if user_input not in options:
        print("Please enter a valid option!")
        continue

    random_number: int = random.randint(0, 2)
    computer_pick = options[random_number] #ignore
    print("computer picked", computer_pick + ".")

    if (user_input == "rock" and computer_pick == "scissors") or \
       (user_input == "paper" and computer_pick == "rock") or \
       (user_input == "scissors" and computer_pick == "paper"):
        print("You won!")
        user_wins += 1
    else:
        print("You lost!")
        computer_wins += 1

print("You won", user_wins, "times")
print("Computer won", computer_wins, "times")
print("Goodbye now!")


