import time
import random

def hangman():

    greeting = input("Welcome User, what is your name? ")
    print(f"-_- Welcome to HangMan, {greeting} -_-")
    time.sleep(3)

    word_list = ["Python", "rust", "Syntax", "Error", "Library"]

    random_word = random.choice(word_list).lower()
    print("Characters =", len(random_word))
    print(random_word)

    display_word = []

    for letter in random_word:
        display_word += "_"

    print(display_word)

    game_over = False

    while not game_over:
        guess = input("Guess a letter: ").lower()

        for position in range(len(random_word)):
            letter = random_word[position]

            if letter == guess:
                display_word[position] = letter

        print(display_word)

        if "_" not in display_word:
            print("You Win")
            game_over = True

hangman()