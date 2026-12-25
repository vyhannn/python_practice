import random


choices = ["rock", "paper", "scissors"]

wins = 0
losses = 0
draws = 0

print("===== ROCK PAPER SCISSORS =====")


while True:
    print("\nAvailable choices:")

    for index, choice in enumerate(choices, start = 1):
        print(f"{index}.{choice.capitalize()}")

    print("Type 'quit' to stop the game.")

    player = input("\nEnter your choice: ").strip().lower()

    if player in ["1", "2", "3"]:
        player = choices[int(player) - 1]

    if player == "quit":
        break

    if player not in choices:
        print("\nInvalid choice! Please check your spelling and try again.")
        continue

    computer = random.choice(choices)

    print(f"Computer chose: {computer}")

    if player == computer:
        print("\nIt's a tie")
        draws += 1

    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        print("\nYou win!")
        wins += 1
    else:
        print("\nYou lose!")
        losses += 1


print("\n===== FINAL RESULTS =====")
print(f"Total rounds: {wins + losses + draws}")
print(f"Total wins: {wins}")
print(f"Total losses: {losses}")
print(f"Total draws: {draws}")
