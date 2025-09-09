import random

print(f"lets start rock paper sissor game :")

player_input = input("Enter your choice (rock, paper, sissor): ")
computer_choice = random.choice(["rock", "paper", "sissor"])
  
print(f"you choose {player_input} and computer choose {computer_choice}")

if player_input == computer_choice:
    print("the game is draw")
elif player_input == "rock" and computer_choice == "sissor":
    print("you won the game")
elif player_input == "paper" and computer_choice == "rock":
    print("you won the game")
elif player_input == "sissor" and computer_choice == "paper":
    print("you won the game")
else:
    print("you lost the game")
