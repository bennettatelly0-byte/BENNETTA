import random

def guessing_game():
    # Random number from 0 to 10
    secret = random.randint(0, 10)

    try:
        guess = int(input("Guess a number between 0 and 10: "))
    except ValueError:
        print("Error: Please enter a valid INTEGER.")
        return

    if guess == secret:
        print("Numbers match! 🎉 You guessed correctly.")
    elif guess > secret:
        print("Chosen number is too high.")
    elif guess < secret:
        print("Chosen number is too low.")

    print(f"(The correct number was: {secret})")

# Run the game
guessing_game()