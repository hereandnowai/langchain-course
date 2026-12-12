# 6_memory.py: memory per visitor, each visitor has their own notebook (a thread)
from langchain.agents import create_agent  # builds an agent: the model plus the loop around it
from langchain.chat_models import init_chat_model  # sets up the chat model
from langgraph.checkpoint.memory import InMemorySaver  # a notebook shelf kept in the computer's memory
from settings import MODEL  # the model name from settings.py

agent = create_agent(  # an agent that can remember
    model=init_chat_model(MODEL, temperature=0.5, reasoning=False),  # the brain, thinking off so it answers fast
    tools=[],  # no tools this time, we only test memory
    system_prompt="You are a helpful travel assistant.",  # its job description
    checkpointer=InMemorySaver(),  # saves the conversation after every step, so the agent can remember it
)


def ask(visitor: str, thread_id: str, question: str) -> None:  # one visitor asks one question
    config = {"configurable": {"thread_id": thread_id}}  # the thread id is the name of the visitor's notebook
    result = agent.invoke({"messages": [{"role": "user", "content": question}]}, config)  # only this notebook is read and written
    print(f"{visitor}: {question}")  # who asked what
    print(f"  ANSWER: {result['messages'][-1].text}")  # the agent's answer for this visitor


# Emma's notebook is "emma" and Liam's notebook is "liam".
# The agent only reads the notebook whose name we pass, so Liam never sees what Emma said:
# just like a doctor who opens only the file of the patient in the room.
ask("Emma", "emma", "My name is Emma. I want to visit Lisbon.")  # Emma's first message goes into the "emma" notebook
ask("Emma", "emma", "What is my name, and where do I want to go?")  # the agent reads the "emma" notebook and remembers
ask("Liam", "liam", "What is my name?")  # a new, empty notebook: the agent cannot know
ask("Liam", "liam", "Where does Emma want to go?")  # Emma's notebook is not open here, so the agent cannot know
