import random

WORDS = ["python", "computer", "program", "coding", "college"]
MAX_WRONG_GUESSES = 6


def play_hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("\n=== HANGMAN GAME ===")
    print("Guess the hidden word one letter at a time.")
    print(f"You can make {MAX_WRONG_GUESSES} incorrect guesses.")

    while wrong_guesses < MAX_WRONG_GUESSES:
        shown_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )
        print(f"\nWord: {shown_word}")
        print(f"Incorrect guesses remaining: {MAX_WRONG_GUESSES - wrong_guesses}")

        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You guessed the word.")
            return

        guess = input("Enter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabetic letter.")
            continue

        if guess in guessed_letters:
            print("You have already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Sorry, that letter is not in the word.")

    print(f"\nGame over! The word was '{secret_word}'.")


if __name__ == "__main__":
    play_hangman()
