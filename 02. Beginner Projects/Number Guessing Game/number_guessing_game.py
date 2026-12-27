import random

number = random.randint(1,100)

attempts = 0

print("===== NUMBER GUESSING GAME =====")
print("Guess a number between 1 and 100.")

while True:
    guess = int(input("\nPlease enter your guess: "))
    attempts += 1

    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.)")
        continue

    if guess > number:
        print("Too High! Guess a lower number.")

    elif guess < number:
        print("Too Low! Guess a higher number.")
    
    else:
        print("\nYour guess was correct!")
        print("Congratulations!")
        break

print(f"\nYour total attempts: {attempts}")