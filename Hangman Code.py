import random

def hangman():
    # Predefined list of fruit names
    words = ["apple", "orange", "grape", "mango", "peach"]
    word = random.choice(words)  # Randomly choose a word
    guessed_correctly = []       # List to track correct guesses
    guessed_wrong = []           # List to track wrong guesses
    tries = 6                    # Limit wrong guesses to 6

    print("Welcome to Fruit Hangman!")
    print("Guess the fruit name, one letter at a time.")

    while tries > 0:
        output = ''
        for letter in word:
            if letter in guessed_correctly:
                output += letter
            else:
                output += "_ "
        print("\nWord:", output)

        if output == word:
            print("You guessed it right! The word was:", word)
            break

        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single alphabet only.")
            continue

        if guess in guessed_correctly or guess in guessed_wrong:
            print("You already guessed that letter.")
        elif guess in word:
            guessed_correctly.append(guess)
            print("Correct!")
        else:
            guessed_wrong.append(guess)
            tries -= 1
            print("Wrong guess. Tries left:", tries)

    if tries == 0:
        print("Game Over. The word was:", word)

# Run the game
hangman()

