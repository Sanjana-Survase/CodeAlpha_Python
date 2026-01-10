import random

# List of 5 predefined words
words = ["python", "coding", "hangman", "simple", "random"]

# Select a random word
secret_word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_guesses = 6

print("=== Hangman Game ===")
print("You have 6 incorrect guesses allowed.")

while incorrect_guesses < max_guesses:
    # Display current word status
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display.strip())

    # Check if word is fully guessed
    if "_" not in display:
        print("🎉 Congratulations! You guessed the word:", secret_word)
        break

    # Take input
    guess = input("Guess a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in secret_word:
        print("Good guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess! Remaining attempts:", max_guesses - incorrect_guesses)

# Game over condition
if incorrect_guesses == max_guesses:
    print("\nGame Over! The word was:", secret_word)
