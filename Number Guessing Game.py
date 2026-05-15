#Number Guessing Game

import random

secret_number = random.randint(1, 10)
attempts = 3

print("----- Number Guessing Game -----")
print("You have 3 attempts to guess the number (1-10)")

while attempts > 0:
    guess = int(input("Enter your guess: "))

    if guess == secret_number:
        print("🎉 Correct! You guessed the number.")
        break
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Too low!")

    attempts -= 1
    print("Remaining attempts:", attempts)

if attempts == 0:
    print("Game Over! The correct number was:", secret_number)