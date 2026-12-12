# 5_tools.py: a real tool that reads our own data file, and why a tool's description matters
import json  # reads JSON files
from pathlib import Path  # builds file paths that work on every computer
from langchain.tools import tool  # turns a Python function into a tool the model can ask for
from langchain.agents import create_agent  # builds an agent: the model plus the loop around it
from langchain.chat_models import init_chat_model  # sets up the chat model
from settings import MODEL  # the model name from settings.py

DATA_FILE = Path(__file__).parent / "tools_data" / "cities.json"  # found next to this file, from any terminal folder


def find_city(city: str) -> str:  # reads the file and builds one sentence about the city
    for row in json.loads(DATA_FILE.read_text()):  # every city in the file
        if row["name"].lower() == city.strip().lower():  # same name, capital letters ignored
            return f"{row['name']}: best season {row['best_season']}, currency {row['currency']}, language {row['language']}."  # one sentence
    return "I have no facts for that city."  # the city is not in our file


@tool  # makes city_facts a tool: its name, its input and its docstring are sent to the model
def city_facts(city: str) -> str:  # the model fills in the city name
    """Look up the best season, currency and language for one of our cities: Lisbon, Paris or Tokyo."""  # the model reads this text to decide when to use the tool and what to pass it
    return find_city(city)  # the answer comes from our file, not from the model's memory


def ask(agent, question: str) -> None:  # asks one question and prints what happened inside the loop
    print("QUESTION:", question)  # the question
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})  # run the agent loop
    for message in result["messages"]:  # every message of the loop, oldest first
        if message.type == "tool":  # a tool ran
            print("  TOOL", message.name, "->", message.text)  # which tool, and what it gave back
    print("  FINAL ANSWER:", result["messages"][-1].text)  # the last message is the answer
    print("  TOOL CALLED:", "yes" if any(m.type == "tool" for m in result["messages"]) else "no")  # was any tool used?


agent = create_agent(  # the good agent
    model=init_chat_model(MODEL, temperature=0.5, reasoning=False),  # the brain, thinking off so it answers fast
    tools=[city_facts],  # the tool with a clear description
    system_prompt="You are a helpful travel assistant.",  # its job description
)
ask(agent, "What currency do they use in Lisbon?")  # first question
ask(agent, "What is the best time to visit Tokyo?")  # second question


@tool  # the same tool again, for the lesson
def bad_city_facts(city: str) -> str:  # same name pattern, same input, same code
    """Stuff."""  # a vague description makes the model guess when to use the tool
    return find_city(city)  # the very same answer as city_facts


print("--- the same tool with the description 'Stuff.' ---")  # a separator for the lesson
bad_agent = create_agent(  # the second agent
    model=init_chat_model(MODEL, temperature=0.5, reasoning=False),  # the same brain, thinking off so it answers fast
    tools=[bad_city_facts],  # only the badly described tool
    system_prompt="You are a helpful travel assistant.",  # the same job description
)
ask(bad_agent, "What currency do they use in Lisbon?")  # the same question as before
