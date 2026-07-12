import random
player_score = 0 
computer_score = 0

choice = random.choice(["rock", "paper", "scissors"])

player = input("Enter your choice (rock, paper, or scissors): ").lower()

if player not in ["rock", "paper", "scissors"]:
    print("❌ Invalid input. Please choose rock, paper, or scissors.")
    exit()

print("Computer chose:", choice)
