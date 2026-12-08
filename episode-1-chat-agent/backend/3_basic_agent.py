# 3_basic_agent.py: our first agent (from the LangChain quickstart), a model plus one tool, on our own computer
from langchain.agents import create_agent  # builds an agent: the model plus the loop around it
from langchain.chat_models import init_chat_model  # sets up the chat model
from settings import MODEL  # the model name from settings.py


def get_weather(city: str) -> str:  # a tool is just a Python function
    """Get weather for a given city."""  # the model reads this line to know what the tool does
    return f"It's always sunny in {city}!"  # a pretend answer, so we can see the tool was used


agent = create_agent(  # model + tools + instructions = an agent
    model=init_chat_model(MODEL, reasoning=False, num_ctx=8192),  # the brain
    tools=[get_weather],  # what it is allowed to use
    system_prompt="You are a helpful assistant",  # its job description
)

result = agent.invoke(  # run the agent until it has a final answer
    {"messages": [{"role": "user", "content": "What's the weather in San Francisco?"}]}  # our question
)

for message in result["messages"]:  # every message the agent produced, in order
    message.pretty_print()  # show its type and what is inside
print("FINAL:", result["messages"][-1].content_blocks)  # the last message, as the docs print it
