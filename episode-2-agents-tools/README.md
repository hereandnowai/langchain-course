# Episode 2 of 5: agents, tools, memory, streaming and structured output

LangChain Full Course by HERE AND NOW AI. Continues the Episode 1 chat screen, Caramel AI.
The model runs on your own laptop with Ollama: no account, no key.

## What you need (official links)
- Visual Studio Code: https://code.visualstudio.com/
- uv: https://docs.astral.sh/uv/getting-started/installation/
- Node.js (LTS): https://nodejs.org/
- Ollama: https://ollama.com/download

## Get the model (once)
```sh
ollama pull qwen3.5:4b         # about 4 GB, runs on a normal laptop
```
Pick another model in `backend/settings.py` (a bigger, optional one is in the same file).

## Run the Python programs
```sh
cd backend
uv sync                        # installs langchain, langchain-ollama, langgraph-cli[inmem]
uv run 4_agent_loop.py         # the agent loop, message by message
uv run 5_tools.py              # a tool that reads tools_data/cities.json, and a vague tool description
uv run 6_memory.py             # one notebook (thread) per visitor: Emma and Liam
uv run 7_streaming.py          # steps (updates) and pieces of the answer (messages)
uv run 8_structured.py         # a TripIdea object instead of free text
```
The Episode 1 programs (`1_model.py`, `2_messages.py`, `3_basic_agent.py`) are still here.

## Run the chat screen
Terminal 1 (the agent server):
```sh
cd backend
uv run langgraph dev --no-browser   # the agent is now at http://127.0.0.1:2024
```
Terminal 2 (the screen):
```sh
cd frontend
npm install
npm run dev                    # open http://localhost:5173
```
Press "New visitor" to start a new conversation thread. Real outputs: `output.txt`.
