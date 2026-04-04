import ollama

while True:
    user = input("You: ")

    if user == "bye":
        break
    res = ollama.chat(
        model="llama3", 
        messages=[{"role": "user", "content": user}]
    )

    print("Bot: ", res['message']['content'])