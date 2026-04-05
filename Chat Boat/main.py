import random
import datetime
from data import *

# Function to process input
def get_response(user_input):
    user_input = user_input.lower().strip()

    # Greetings
    if user_input in GREETINGS:
        return random.choice(GREET_RESPONSES)

    # How are you
    elif user_input in HOW_ARE_YOU:
        return random.choice(HOW_RESPONSES)

    # Keywords
    elif user_input in KEYWORD_RESPONSES:
        if user_input == "time":
            return "Current time is " + datetime.datetime.now().strftime("%H:%M:%S")

        elif user_input == "date":
            return "Today's date is " + str(datetime.date.today())

        elif user_input == "name":
            return "My name is " + BOT_NAME

        elif user_input == "joke":
            return random.choice(JOKES)

    # Exit
    elif user_input == "bye":
        return "Goodbye 👋"

    # Default
    else:
        return random.choice(DEFAULT_RESPONSES)


# Main chatbot loop
def chatbot():
    print(f"{BOT_NAME}: Hello! Type 'bye' to exit.")

    while True:
        user_input = input("You: ")

        response = get_response(user_input)
        print(f"{BOT_NAME}: {response}")

        if user_input.lower() == "bye":
            break


# Run
chatbot()