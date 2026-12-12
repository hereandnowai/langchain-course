# 8_structured.py: a trip idea as a real object with fixed fields, not only a sentence
import json  # reads JSON files
from pathlib import Path  # builds file paths that work on every computer
from pydantic import BaseModel  # describes the shape of an object: its fields and their types
from langchain.agents import create_agent  # builds an agent: the model plus the loop around it
from langchain.chat_models import init_chat_model  # sets up the chat model
from langchain.tools import tool  # turns a Python function into a tool
from settings import MODEL  # the model name from settings.py

DATA_FILE = Path(__file__).parent / "tools_data" / "cities.json"  # found next to this file, from any terminal folder


@tool  # the same city_facts tool as in 5_tools.py
def city_facts(city: str) -> str:  # the model fills in the city name
    """Look up the best season, currency and language for one of our cities: Lisbon, Paris or Tokyo."""  # the model reads this text to decide when to use the tool and what to pass it
    for row in json.loads(DATA_FILE.read_text()):  # every city in the file
        if row["name"].lower() == city.strip().lower():  # same name, capital letters ignored
            return f"{row['name']}: best season {row['best_season']}, currency {row['currency']}, language {row['language']}."  # one sentence
    return "I have no facts for that city."  # the city is not in our file


class TripIdea(BaseModel):  # the shape every answer must have, like a form with four boxes
    city: str  # the city to visit, as text
    best_month: str  # the best month to go, as text
    budget_euro: int  # the budget in euros, a whole number
    activities: list[str]  # things to do, a list of short texts


agent = create_agent(  # an agent that must fill in the TripIdea form
    model=init_chat_model(MODEL, temperature=0.5, reasoning=False),  # the brain, thinking off so it answers fast
    tools=[city_facts],  # it may look up our city facts first
    response_format=TripIdea,  # the answer must be a TripIdea object, not free text
    system_prompt="You plan trips. Use the city facts tool before you answer. Then give your answer by calling the TripIdea tool.",  # its job, and how to hand in the form
)

result = agent.invoke(  # run the agent loop
    {"messages": [{"role": "user", "content": "Plan a three-day trip to Lisbon for a budget of 900 euros."}]}  # the request
)
trip = result["structured_response"]  # the filled-in TripIdea object, stored under "structured_response"

# Because the answer is an object, a program can read each field by name, check its type and use it:
# trip.budget_euro is a number we can add up, and trip.activities is a list we can show as cards.
print("TRIP")  # the label
print("  city:", trip.city)  # field 1
print("  best_month:", trip.best_month)  # field 2
print("  budget_euro:", trip.budget_euro)  # field 3, a whole number
print("  activities:", trip.activities)  # field 4, a list
print("JSON:", trip.model_dump_json())  # the same trip as JSON text, ready to send to a web page
