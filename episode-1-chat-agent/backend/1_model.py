# 1_model.py: talk to an AI model through LangChain, three ways (invoke, stream, batch)
from langchain.chat_models import init_chat_model  # LangChain's one function to set up any chat model
from settings import MODEL  # the model name we picked in settings.py

model = init_chat_model(  # build the model object
    MODEL,  # which provider and which model, "provider:model"
    reasoning=False,  # no long hidden thinking before answering, so answers come fast
    num_ctx=8192,  # how many tokens the model keeps in mind at once
    temperature=0.5,  # how creative the answer is (0 = always the same, higher = more varied)
)

# 1. invoke: send one question, wait for the whole answer
response = model.invoke("Why do parrots talk? Answer in one sentence.")  # returns one AI message
print("INVOKE:", response.text)  # .text is the plain answer text

# 2. stream: get the answer piece by piece, as it is written
print("STREAM:", end=" ")  # label, stay on the same line
for chunk in model.stream("What color is the sky? Answer in one short sentence."):  # each chunk is a small piece
    print(chunk.text, end="|", flush=True)  # print each piece with a | so we can see where pieces end
print()  # finish the line

# 3. batch: send several questions at the same time
questions = [  # three separate questions
    "In one sentence: why do parrots have colorful feathers?",
    "In one sentence: how do airplanes fly?",
    "In one sentence: what is quantum computing?",
]
for answer in model.batch(questions):  # all three are sent together, answers come back in order
    print("BATCH:", answer.text)  # one line per answer
