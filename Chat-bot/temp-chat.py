import random

name = None
awaiting_name = False
bot_name = "Chatbot"
awaiting_bot_name = False

greetings = [
    "Hi there! How can I help you?",
    "Hey! What's up?",
    "Hello! How can I assist you today?",
    "Hey buddy! Need any help?"
]

how_are_you_responses = [
    "I'm doing great! Thanks for asking ",
    "All systems running smoothly!",
    "Doing awesome! How about you?"
]

bot_name_responses = [
    "I'm your chatbot assistant.",
    "You can call me your assistant",
    "I'm a simple chatbot for now."
]

unknown_responses = [
    "I don't understand that yet.",
    "Still learning... can you try something else?",
    "Hmm, I’m not trained for that yet."
]

capabilities = [
    "Right now, I’m a predefined logic chatbot. I can chat with you and remember your name.",
    "I’m still rule-based, but I can respond dynamically and store your name during our conversation.",
    "I don’t have AI yet, but I can handle basic conversations and personalize responses using your name."
]

farewells = [
    "Goodbye!",
    "See you soon!",
    "Bye! Take care "
]

while True:
    user_input = input("You: ").lower().strip()

    if awaiting_bot_name:
        bot_name = user_input.strip().title()
        print(f"{bot_name}: Nice! I like my new name 😄")
        awaiting_bot_name = False
        continue

    if awaiting_name:
        name = user_input.strip().title()
        print(f"{bot_name}: Nice to meet you, {name}!")
        awaiting_name = False
        continue

    if user_input == "bye":
        print(f"{bot_name}:", random.choice(farewells))
        break

    elif "hello" in user_input or "hey" in user_input:
        if name:
            print(f"{bot_name}: {random.choice(greetings)} {name}!")
        else:
            print(f"{bot_name}:", random.choice(greetings))

    elif "how are you" in user_input:
        print(f"{bot_name}:", random.choice(how_are_you_responses))

    elif "what is your name" in user_input:
        if bot_name != "Chatbot":
            print(f"{bot_name}: My name is {bot_name}.")
        else:
            print(f"{bot_name}:", random.choice(bot_name_responses))
            print(f"{bot_name}: Would you like to give me a name?")

    elif user_input in ["yes", "yeah", "sure", "ok"]:
        print(f"{bot_name}: Great! What would you like to name me?")
        awaiting_bot_name = True

    elif user_input in ["no", "nope", "nah"]:
        print(f"{bot_name}: No problem! You can call me {bot_name}.")

    elif "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip().title()
        print(f"{bot_name}: Nice to meet you, {name}!")

    elif any(q in user_input for q in ["who am i", "do you know my name"]):
        if name:
            print(f"{bot_name}: You are {name}!")
        else:
            print(f"{bot_name}: I don't know your name yet. What should I call you?")
            awaiting_name = True

    elif any(q in user_input for q in ["what can you do", "help", "what do you do"]):
        if name:
            print(f"{bot_name}: {name}, {random.choice(capabilities)}")
        else:
            print(f"{bot_name}:", random.choice(capabilities))

    else:
        print(f"{bot_name}:", random.choice(unknown_responses))