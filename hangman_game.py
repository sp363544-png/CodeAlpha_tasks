"""
Hangman Game
------------
A simple text-based console game where the player guesses a hidden word
one letter at a time. The player has 6 incorrect guesses before losing.

Key concepts used: random, while loop, if-else, strings, lists.
"""

import random

# Predefined list of words to choose from
WORD_LIST = ["python", "hangman", "developer", "keyboard", "console"]

MAX_INCORRECT_GUESSES = 6

HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    ---------
    """,
]


def choose_word(word_list):
    """Randomly select a word from the given list."""
    return random.choice(word_list)


def display_word(word, guessed_letters):
    """Return the word with unguessed letters shown as underscores."""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()


def play_hangman():
    word = choose_word(WORD_LIST)
    guessed_letters = []
    incorrect_guesses = 0

    print("=" * 40)
    print("        WELCOME TO HANGMAN GAMES")
    print("=" * 40)
    print(f"Guess the word! It has {len(word)} letters.")
    print(f"You have {MAX_INCORRECT_GUESSES} incorrect guesses allowed.\n")

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        print(HANGMAN_STAGES[incorrect_guesses])
        print("Word: " + display_word(word, guessed_letters))
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        print(f"Incorrect guesses remaining: {MAX_INCORRECT_GUESSES - incorrect_guesses}")

        guess = input("\nGuess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("\n>> Please enter a single valid letter.\n")
            continue

        if guess in guessed_letters:
            print(f"\n>> You already guessed '{guess}'. Try a different letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"\n>> Good guess! '{guess}' is in the word.\n")
            # Check for win condition
            if all(letter in guessed_letters for letter in word):
                print(HANGMAN_STAGES[incorrect_guesses])
                print(f"Word: {display_word(word, guessed_letters)}")
                print("\n" + "=" * 40)
                print(f"🎉 Congratulations! You guessed the word: '{word}'")
                print("=" * 40)
                return
        else:
            incorrect_guesses += 1
            print(f"\n>> Sorry, '{guess}' is not in the word.\n")

    # If loop ends without winning, player has lost
    print(HANGMAN_STAGES[incorrect_guesses])
    print("\n" + "=" * 40)
    print(f"💀 Game Over! You've run out of guesses.")
    print(f"The word was: '{word}'")
    print("=" * 40)


def main():
    play_again = "yes"
    while play_again == "yes":
        play_hangman()
        play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()

    print("\nThanks for playing Hangman Games! Goodbye.")


if __name__ == "__main__":
    main()
