import random

def play_game():
    words = ["python", "apple", "table", "chair", "laptop", "mobile", "keyboard"]
    word = random.choice(words)
    word_list = list(word)

    display = ["_"] * len(word_list)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6
    score = 0
    hint_used = False

    print("\n Welcome to Hangman Game!")

    while wrong_guesses < max_wrong and "_" in display:

        print("\nWord:", " ".join(display))
        print("Guessed Letters:", guessed_letters)
        print(f"Attempts Left: {max_wrong - wrong_guesses}")

        choice = input("\nEnter a letter OR type 'hint': ").lower()

        # IF-ELIF-ELSE use
        if choice == "hint":
            if hint_used == False:
                for letter in word_list:
                    if letter not in guessed_letters:
                        print(" Hint Letter:", letter)
                        guessed_letters.append(letter)
                        hint_used = True
                        break
            else:
                print(" Hint already used!")

        elif len(choice) != 1:
            print(" Enter only ONE letter!")

        elif choice in guessed_letters:
            print(" Already guessed!")

        elif choice in word_list:
            print(" Correct Guess!")
            guessed_letters.append(choice)
            score += 10

            for i in range(len(word_list)):
                if word_list[i] == choice:
                    display[i] = choice

        else:
            print(" Wrong Guess!")
            guessed_letters.append(choice)
            wrong_guesses += 1
            score -= 5

    # Game result
    if "_" not in display:
        print("\n You WON!")
        print("Word was:", "".join(word_list))
        print("Score:", score)

    else:
        print("\n You LOST!")
        print("Word was:", "".join(word_list))
        print("Score:", score)


# MAIN LOOP (Replay system)
while True:
    play_game()

    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again == "yes":
        continue
    elif again == "no":
        print(" Thanks for playing!")
        break
    else:
        print(" Invalid input! Exiting game.")
        break