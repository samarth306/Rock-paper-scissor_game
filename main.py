import random

choices = ["rock", "paper", "scissors"]

wins = 0
losses = 0
ties = 0

print("=== Rock Paper Scissors ===")
print("r = rock, p = paper, s = scissors, q = quit")
print()

while True:
    move = input("Your move: ").strip().lower()

    if move == "q":
        print(f"\nGame Over! W:{wins} L:{losses} T:{ties}")
        break

    if move == "r":
        player = "rock"
    elif move == "p":
        player = "paper"
    elif move == "s":
        player = "scissors"
    else:
        print("Wrong input! Please choose: r, p, or s")
        continue

    computer = random.choice(choices)
    print(f"You:      {player}")
    print(f"Computer: {computer}")

    if player == computer:
        print("It's a Tie!")
        ties += 1
    elif (player == "rock"     and computer == "scissors") or \
         (player == "paper"    and computer == "rock")     or \
         (player == "scissors" and computer == "paper"):
        print("You Won!")
        wins += 1
    else:
        print("You Lost!")
        losses += 1

    print(f"Score -> Wins: {wins}  Losses: {losses}  Ties: {ties}")
    print()
