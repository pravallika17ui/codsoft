import random

choices = ["rock", "paper", "scissors"]

while True:
    user = input("Enter rock, paper, or scissors: ").lower()

    computer = random.choice(choices)

    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win!")

    elif user in choices:
        print("Computer wins!")

    else:
        print("Invalid input!")

    play = input("Play again? (yes/no): ").lower()
    if play != "yes":
        break