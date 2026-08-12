import random

def guessing_game():
    print("=" * 40)
    print("        GUESSING GAME")
    print("=" * 40)

    number = random.randint(1, 100)
    attempts = 0

    print("I have selected a number between 1 and 100.")
    print("Try to guess the number!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            if guess < number:
                print("Too low! Try again.")

            elif guess > number:
                print("Too high! Try again.")

            else:
                print("\nCongratulations! You guessed the correct number.")
                print(f"The number was: {number}")
                print(f"Number of attempts: {attempts}")
                break

        except ValueError:
            print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    guessing_game()
