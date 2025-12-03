import random
import sys

# pre-requisites
symbols = ["""Rock
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""",
"""Paper
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""",
"""Scissors
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""]
def right(choice):
    value_list=[0,1,2]
    return value_list[(value_list.index(choice)+1)%len(value_list)]

print("\n!!Welcome to Rock Paper Scissors Game!!\n\nWhat do you choose? Type \n0 for Rock\n1 for Paper\n2 for Scissors\n")

result="DRAW"
while result=="DRAW":
    user_choice = int(input())
    while user_choice not in range(0,3):
        print("Please enter a valid number or '#' to exit the game\n")
        user_choice = input()
        if user_choice=='#':
            sys.exit()
        user_choice = int(user_choice)
    print(f"\nYour Choice\n\n{symbols[user_choice]}")

    computer_choice = random.randint(0,2)
    print(f"\nComputer's Choice\n\n{symbols[computer_choice]}")

    if user_choice==computer_choice:
        result="DRAW"
        print("It's a draw! Play again.\n")
    elif computer_choice==right(user_choice):
        result="You LOSE!"
    else:
        result="You WIN!"

print(result)
print("\nThanks for playing the game. See you again!\n")