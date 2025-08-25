import random

user_choice = input("CHOOSE rock / paper / scissors: ")
options = ["rock","paper","scissors"]
computer_choice = random.choice(options)

print(f"\n YOU CHOSE:  {user_choice}")
print(f"\nCOMPUTER CHOSE: {computer_choice}")

if user_choice == computer_choice:
    result = "It's a tie!"
elif(
    (user_choice == "rock" and computer_choice == "scissors") or \
    (user_choice == "scissors" and computer_choice == "paper") or \
    (user_choice == "paper" and computer_choice == "rock")
    ):
   result = "you win!"
else:
   result = "you lose!"

print(result)

play_again = input("\nDo you want to play again?(yes/no): ")
if play_again == "yes":
    print("🔥 Restart the program to play again!")
else:
    print("👋 Thanks for playing!")
