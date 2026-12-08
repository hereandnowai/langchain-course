# 2_messages.py: a conversation is a list of messages, and each message has a role
from langchain.chat_models import init_chat_model  # sets up the chat model
from langchain.messages import SystemMessage, HumanMessage, AIMessage  # the three message types we write ourselves
from settings import MODEL  # the model name from settings.py

model = init_chat_model(MODEL, reasoning=False, num_ctx=8192)  # same model as before, thinking off

conversation = [  # the whole conversation so far, oldest first
    SystemMessage("You are a helpful assistant that translates English to French."),  # the job description
    HumanMessage("Translate: I love programming."),  # what the person said
    AIMessage("J'adore la programmation."),  # what the AI answered earlier (we write it in ourselves)
    HumanMessage("Translate: I love building applications."),  # the new question
]

response = model.invoke(conversation)  # send all four messages, get one new AI message back
print("TYPE: ", type(response).__name__)  # the answer is an AIMessage
print("TEXT: ", response.text)  # the translated sentence
print("USAGE:", response.usage_metadata)  # token counts: question in, answer out, total

same_as_dicts = [  # the same conversation, written as plain dictionaries instead
    {"role": "system", "content": "You are a helpful assistant that translates English to French."},
    {"role": "user", "content": "Translate: I love programming."},
    {"role": "assistant", "content": "J'adore la programmation."},
    {"role": "user", "content": "Translate: I love building applications."},
]
print("DICTS:", model.invoke(same_as_dicts).text)  # same kind of answer, LangChain accepts both forms
