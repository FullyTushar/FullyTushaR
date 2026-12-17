"""Guess the number game — the computer picks 1-100, you guess."""
import random


def play():
    secret = random.randint(1, 100)
    attempts = 0
    print("I'm thinking of a number between 1 and 100...")
    while True:
        guess = int(input("Your guess: "))
        attempts += 1
        if guess < secret:
            print("Too low! 📉")
        elif guess > secret:
            print("Too high! 📈")
        else:
            print(f"🎉 Correct! You got it in {attempts} attempts.")
            break


if __name__ == "__main__":
    play()
