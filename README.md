# Guessing Game

A Python-based guessing game developed as part of the Prodigy Infotech Software Development Internship - Task 02.

## Description

The program generates a random number between 1 and 100 and challenges the user to guess it. The program provides feedback if the guess is too high or too low and continues until the correct number is guessed. It also displays the total number of attempts taken to win the game.

## Features

- Generates a random number between 1 and 100
- Accepts user guesses
- Provides "Too high" and "Too low" feedback
- Counts the number of attempts
- Displays the correct number after winning
- Handles invalid input
- Continues until the correct number is guessed

## Technologies Used

- Python 3
- Google Colab for development and testing
- GitHub for version control and project management

## How to Run

1. Make sure Python 3 is installed on your system.
2. Download or clone this repository.
3. Open `guessing_game.py`.
4. Run the program.
5. Enter a number between 1 and 100.
6. Continue guessing based on the feedback provided.
7. The game ends when the correct number is guessed.

Testing

The program was tested successfully using Google Colab with multiple guesses. The program correctly provided feedback for guesses that were too high or too low and displayed the number of attempts after the correct guess.

Author

Abhirami M


## Sample Output

```text
========================================
        GUESSING GAME
========================================
I have selected a number between 1 and 100.
Try to guess the number!

Enter your guess: 66
Too high! Try again.

Enter your guess: 20
Too low! Try again.

Enter your guess: 44

Congratulations! You guessed the correct number.
The number was: 44
Number of attempts: 12

