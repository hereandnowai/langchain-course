# 7_streaming.py: watch the agent work, step by step (updates) and piece by piece (messages)
from langchain.agents import create_agent  # builds an agent: the model plus the loop around it
from langchain.chat_models import init_chat_model  # sets up the chat model
from langchain.tools import tool  # turns a Python function into a tool
from settings import MODEL  # the model name from settings.py


@tool  # makes get_weather a tool the model can ask for
def get_weather(city: str) -> str:  # the model fills in the city name
    """Get weather for a given city."""  # the model reads this line to decide when to use the tool
    return f"It's always sunny in {city}!"  # a pretend answer, so we can see the tool was used


agent = create_agent(  # model + tools + instructions = an agent
    model=init_chat_model(MODEL, temperature=0.5, reasoning=False),  # the brain, thinking off so it answers fast
    tools=[get_weather],  # the one tool it may use
    system_prompt="You are a helpful assistant",  # its job description
)

# 1. updates: shows the agent's steps, one at a time, as each one finishes
question = {"messages": [{"role": "user", "content": "What's the weather in Paris?"}]}  # the first question
for update in agent.stream(question, stream_mode="updates"):  # one update per finished step
    for step, data in update.items():  # the step's name ("model" or "tools") and what it produced
        last = data["messages"][-1] if data and data.get("messages") else None  # the newest message of this step, if any
        print("STEP:", step, "->", type(last).__name__ if last else "no messages")  # which step, and what kind of message it made

# 2. messages: shows the answer as it is written, piece by piece
question = {"messages": [{"role": "user", "content": "What's the weather in Tokyo?"}]}  # the second question
print("ANSWER:", end=" ")  # start the line, stay on it
for piece, details in agent.stream(question, stream_mode="messages"):  # each item is a pair: a piece and details about it
    if details["langgraph_node"] == "model" and piece.text:  # only the model's words (skip the tool's result and empty pieces)
        print(piece.text, end="|", flush=True)  # the piece, a | to show where it ends, shown at once
print()  # finish the line
