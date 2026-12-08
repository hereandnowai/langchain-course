# Episode 1 of 5: your first AI agent, with a chat screen

LangChain Full Course by HERE AND NOW AI. Free, local, no API key.

## What you need (official links)
- Visual Studio Code: https://code.visualstudio.com/
- uv: https://docs.astral.sh/uv/getting-started/installation/
- Node.js (LTS): https://nodejs.org/
- Ollama: https://ollama.com/download

## Pick a model that can use tools
```sh
ollama pull qwen3.5:4b        # recommended for a normal laptop (CPU), supports tool calling
```
Then set `MODEL` in `backend/settings.py`. (In the video we run a bigger Qwen4 35B-A3B model.)

## Run the Python programs
```sh
cd backend
uv sync                        # installs langchain, langchain-ollama, langgraph-cli[inmem]
uv run 1_model.py              # invoke, stream, batch
uv run 2_messages.py           # system, human and AI messages
uv run 3_basic_agent.py        # the docs' first agent, with a weather tool
```

## Run the chat screen
Terminal 1 (the agent server):
```sh
cd backend
uv run langgraph dev --no-browser   # the agent is now at http://localhost:2024
```
Terminal 2 (the screen):
```sh
cd frontend
npm install
npm run dev                    # open http://localhost:5173
```
The prompt that built the screen is in `frontend/PROMPT.md`. Real outputs: `output.txt`.
