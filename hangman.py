"""Terminal Hangman for Python 3. Run this file to play."""

import os
import random

# Keep both text files beside this program, even when running from VS Code.
FOLDER = os.path.dirname(os.path.abspath(__file__))
WORDS_FILE = os.path.join(FOLDER, "words.txt")
RESULTS_FILE = os.path.join(FOLDER, "results.txt")
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# The number of wrong guesses is the index of the picture to print.
STAGES = [
    "  |\n  |\n  |",
    "  |   O\n  |\n  |",
    "  |   O\n  |   |\n  |",
    "  |   O\n  |  /|\n  |",
    "  |   O\n  |  /|\\\n  |",
    "  |   O\n  |  /|\\\n  |  /",
    "  |   O\n  |  /|\\\n  |  / \\",
]
MAX_WRONG = len(STAGES) - 1


def load_words():
    # Create a starter word list if the player only has the Python file.
    if not os.path.exists(WORDS_FILE):
        with open(WORDS_FILE, "w", encoding="utf-8") as file:
            file.write("apple\ncoffee\npython\nbanana\nplanet\nkeyboard\n")
    with open(WORDS_FILE, "r", encoding="utf-8") as file:
        words = [line.strip() for line in file]
    # Keep only plain A-Z words (w = one word), written in capitals.
    return [w.upper() for w in words if w.isascii() and w.isalpha()]


def show_board(hidden, guessed, wrong):
    print("\n  +---+", "  |   |", STAGES[wrong], "=======", sep="\n")
    print("Word    ", " ".join(hidden))
    print("Guessed ", " ".join(guessed))
    print("Chances ", MAX_WRONG - wrong)


def get_guess(guessed):
    while True:
        letter = input("Guess one letter > ").strip().upper()
        if len(letter) != 1 or letter not in ALPHABET:
            print("Enter a single letter from A to Z.")
        elif letter in guessed:
            print("You already tried that letter.")
        else:
            return letter


def play_round(word):
    hidden = ["_"] * len(word)
    guessed = []
    wrong = 0
    while "_" in hidden and wrong < MAX_WRONG:
        show_board(hidden, guessed, wrong)
        letter = get_guess(guessed)
        guessed.append(letter)
        if letter in word:
            # Check every position so one guess reveals repeated letters.
            for i in range(len(word)):
                if word[i] == letter:
                    hidden[i] = letter
        else:
            wrong += 1
            print("That letter is missing.")
    show_board(hidden, guessed, wrong)
    result = "Won" if "_" not in hidden else "Lost"
    print(f"You {result.lower()}! The word was {word}")
    return result


def save_result(name, result, word):
    # Mode "a" adds a line at the end, so earlier games are kept.
    with open(RESULTS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{name} | {result} | {word}\n")


def main():
    print("=== HANGMAN ===")
    print(f"Find the word before you make {MAX_WRONG} wrong guesses.")
    words = load_words()
    if not words:
        print("Add one English word per line to words.txt and restart.")
        return
    name = input("Your name > ").strip() or "Player"
    # A dictionary works like a structure: one record with named fields.
    player = {"name": name, "Won": 0, "Lost": 0}
    again = "y"
    while again in ("y", "yes"):
        word = random.choice(words)
        result = play_round(word)
        player[result] += 1  # result is "Won" or "Lost": the field to raise
        save_result(player["name"], result, word)
        print(player["name"], "| Won", player["Won"], "| Lost", player["Lost"])
        again = input("Play again? (y/n) > ").strip().lower()
    print("Thanks for playing! See results.txt for your game history.")


if __name__ == "__main__":
    main()
