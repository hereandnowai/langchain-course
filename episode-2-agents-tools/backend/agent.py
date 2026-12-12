# agent.py: the agent our chat screen talks to (the local server loads the "agent" below)
from langchain.agents import create_agent  # builds the agent
from langchain.chat_models import init_chat_model  # sets up the chat model
from settings import MODEL  # the model name from settings.py


def get_weather(city: str) -> str:  # the same pretend weather tool as before
    """Get weather for a given city."""  # the model reads this to know when to use it
    return f"It's always sunny in {city}!"  # pretend answer


agent = create_agent(  # model + tools + instructions
    model=init_chat_model(MODEL, temperature=0.5, reasoning=False),  # the brain, thinking off so it answers fast and sticks to the tool results
    tools=[get_weather],  # the one tool it may use
    system_prompt="You are Caramel AI, the friendly travel assistant of HERE AND NOW AI. Use Markdown: short paragraphs, bold for key words, bullet lists for tips.",  # its job, and to format answers nicely
)
