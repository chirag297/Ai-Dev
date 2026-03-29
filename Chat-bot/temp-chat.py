def chat():
    print('Hey Buddy! Type bye to leave.')

chat()

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Chatbot: Goodbye ")
        break
    elif "hello" in user_input:
        print("Chatbot: Hi there!")
    elif "how are you" in user_input:
        print("Chatbot: I'm just code, but I'm doing great ")
    elif "name" in user_input:
        print("Chatbot: I'm your first chatbot!")
    else:
        print("Chatbot: I don't understand that yet.")