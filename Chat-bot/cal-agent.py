from langchain_community.llms import Ollama
from langchain.agents import initialize_agent, Tool
from langchain.agents.agent_types import AgentType

# LLM (Ollama)
llm = Ollama(model="llama3")

# Tool 1: Calculator
def calculator_tool(query):
    try:
        return str(eval(query))
    except:
        return "Error in calculation"

# Tool 2: Simple Search (dummy)
def search_tool(query):
    return f"Searching for: {query} (dummy result)"

tools = [
    Tool(
        name="Calculator",
        func=calculator_tool,
        description="Useful for math calculations"
    ),
    Tool(
        name="Search",
        func=search_tool,
        description="Useful for searching information"
    )
]

# Create Agent
agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# Chat loop
while True:
    user = input("You: ")
    if user == "bye":
        break

    response = agent.run(user)
    print("Bot:", response)