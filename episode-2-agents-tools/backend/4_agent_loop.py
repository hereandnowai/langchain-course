# 4_agent_loop.py: the agent loop, step by step, so we can see every message the agent makes
#
#   question --> MODEL --> answer?  yes --> FINAL ANSWER (the loop stops)
#                  ^         |
#                  |         no, it asks for a tool
#                  |         v
#                  +---- TOOL runs and gives back its result
#
from langchain.agents import create_agent  # builds an agent: the model plus the loop around it
from langchain.chat_models import init_chat_model  # sets up the chat model
from settings import MODEL  # the model name from settings.py


def get_weather(city: str) -> str:  # the tool: a plain Python function the model may ask for
    """Get weather for a given city."""  # the model reads this line to decide when to use the tool
    return f"It's always sunny in {city}!"  # a pretend answer, so we can see the tool was used


agent = create_agent(  # model + tools + instructions = an agent
    model=init_chat_model(MODEL, temperature=0.5, reasoning=False),  # the brain that decides: answer now, or ask for a tool, thinking off so it answers fast
    tools=[get_weather],  # the only tool it may ask for
    system_prompt="You are a helpful assistant",  # its job description
)

result = agent.invoke(  # run the loop until the model gives an answer without asking for a tool
    {"messages": [{"role": "user", "content": "What's the weather in Lisbon?"}]}  # one user message
)

for message in result["messages"]:  # every message of the loop, oldest first
    if message.type == "human":  # the message we sent
        print("QUESTION:", message.text)  # our question
    elif message.type == "ai" and message.tool_calls:  # the model did not answer yet, it asks for a tool
        for call in message.tool_calls:  # it may ask for more than one tool at once
            print("MODEL ASKS FOR TOOL:", call["name"], call["args"])  # which tool, and with what input
    elif message.type == "tool":  # the tool ran, this is its result
        print("TOOL ANSWER:", message.text)  # what the tool gave back to the model
    elif message.type == "ai":  # an AI message with no tool request: the loop stops here
        print("FINAL ANSWER:", message.text)  # the model's answer for us
