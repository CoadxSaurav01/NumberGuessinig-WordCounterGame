#Number Guessing Game and Word Counter.

import random
import string


def guessing_game():
    """Guess a secret number. Fewer attempts means a higher score."""
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("\nI picked a number from 1 to 100. You have 10 attempts.")

    while attempts < max_attempts:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please type a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Stay between 1 and 100.")
            continue

        attempts += 1

        if guess == secret:
            score = (max_attempts - attempts + 1) * 10
            print(f"Correct! Attempts: {attempts}, Score: {score}")
            return score
        elif guess < secret:
            print("Too low.")
        else:
            print("Too high.")

    print(f"Out of attempts. The number was {secret}. Score: 0")
    return 0


def count_words(text):
    """Return a dictionary of word -> how many times it appears."""
    counts = {}
    for word in text.lower().split():
        word = word.strip(string.punctuation)
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def word_counter():
    filename = input("\nText file name (e.g. sample.txt): ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print("File not found. Check the name and folder.")
        return
    except (OSError, UnicodeDecodeError):
        print("Could not read that file. Use a plain text file.")
        return

    counts = count_words(text)
    if not counts:
        print("The file has no words.")
        return

    ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)

    print(f"\nTotal words: {sum(counts.values())}")
    print(f"Different words: {len(counts)}")
    print("Most common words:")
    for word, number in ranked[:5]:
        print(f"  {word}: {number}")


def main():
    total_score = 0

    while True:
        print("\n1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")
        choice = input("Choose 1-3: ").strip()

        if choice == "1":
            total_score += guessing_game()
            print(f"Total score: {total_score}")
        elif choice == "2":
            word_counter()
        elif choice == "3":
            print(f"Goodbye! Final score: {total_score}")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
