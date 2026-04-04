import ollama

# 🔹 Tools
def calculator_tool(query):
    try:
        return str(eval(query))
    except:
        return "Error in calculation"

def search_tool(query):
    return f"Searching for: {query} (dummy result)"


# 🔹 Agent Brain (decides what to do)
def decide_action(user_input):
    prompt = f"""
You are an AI agent.

Decide what action to take:
- If math → use: calculator
- If search/info → use: search
- Otherwise → respond normally

Reply ONLY in this format:
ACTION: <calculator/search/respond>
INPUT: <input>

User: {user_input}
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']


# 🔹 Agent Executor
def run_agent(user_input):
    decision = decide_action(user_input)

    print("\n[Agent Thinking]\n", decision, "\n")

    if "ACTION: calculator" in decision:
        query = decision.split("INPUT:")[-1].strip()
        result = calculator_tool(query)
        return f"Result: {result}"

    elif "ACTION: search" in decision:
        query = decision.split("INPUT:")[-1].strip()
        result = search_tool(query)
        return result

    else:
        response = ollama.chat(
            model="llama3",
            messages=[{"role": "user", "content": user_input}]
        )
        return response['message']['content']


# 🔹 Chat loop
while True:
    user = input("You: ")

    if user.lower() == "bye":
        print("Agent: Goodbye!")
        break

    output = run_agent(user)
    print("Agent:", output)