# NOTES (internal): Episode 2 of 5 build facts, 11 Dec 2026

Built unattended (the owner was asleep): every decision below was made by the builder and is open to the owner's veto.
Episode 1's folder was not touched. Its own build facts are in episode-1-chat-agent/NOTES.md.

## Tree
episode-2-agents-tools/
  .env (comments only, no key) · .gitignore · README.md · PROMPTS.md · NOTES.md · output.txt
  backend/  settings.py · 1_model.py · 2_messages.py · 3_basic_agent.py (Episode 1, unchanged) · agent.py (unchanged)
            4_agent_loop.py · 5_tools.py · 6_memory.py · 7_streaming.py · 8_structured.py · tools_data/cities.json
            langgraph.json · pyproject.toml · uv.lock · .python-version
  frontend/ src/App.tsx (New visitor + thread line) · src/App.css (4 new rules) · src/Markdown.tsx · src/main.tsx · index.html
            PROMPT.md (Episode 1's screen prompt, unchanged) · screenshot.png (new: Episode 2 screen after "New visitor") · package.json

Line counts: 4_agent_loop 38 · 5_tools 56 · 6_memory 28 · 7_streaming 33 · 8_structured 48 · App.tsx 43 · App.css 18 (all under 60).

## Versions (installed 11 Dec 2026)
- Python 3.13.13 · uv 0.11.12 · langchain 1.5.2 · langchain-core 1.9.1 · langchain-ollama 1.2.0 · ollama (Python) 0.6.5
- langgraph 1.2.25 · langgraph-checkpoint 4.3.2 · langgraph-prebuilt 1.1.3 · langgraph-cli 0.4.45 · langgraph-api 0.19.3 · langgraph-runtime-inmem 0.39.0 · pydantic 2.14.4
- Node 26.13.0 · npm 11.20.0 · @langchain/react 1.3.0 · @langchain/langgraph-sdk 1.17.0 · @langchain/core 1.5.2 · react 19.3.1 · typescript 7.0.2 · vite 8.4.1
- Ollama 0.40.21 · model qwen3.5:4b, ID 7f3251fa6878 (mlx runner, nvfp4, 4.5B parameters, 4.0 GB, capabilities: completion, vision, thinking, tools; thinking default on)
- `uv tree --depth 1`: langchain v1.5.2 · langchain-ollama v1.2.0 · langgraph-cli[inmem] v0.4.45

## Setup commands used
- `rsync -a --exclude .venv --exclude node_modules --exclude __pycache__ --exclude .langgraph_api --exclude .git --exclude dist episode-1-chat-agent/ episode-2-agents-tools/`
- backend: `uv sync` · `uv add langchain-ollama` · `uv remove langchain-openrouter` (clean swap: removed langchain-openrouter 0.3.0, openrouter 1.3.263, jsonpath-python)
- frontend: `npm install` (same versions as Episode 1)

## Decisions (made without the owner)
1. Provider: Ollama, `MODEL = "ollama:qwen3.5:4b"` (decided by the caller). Commented optional line for `ollama:orcarouter/Qwen4-35B-A3B-abliterated:mix-31g` (about 30 GB). The .env loader stays.
2. Copy also left out `.langgraph_api` (Episode 1's saved server threads), backend `.git` (empty repo, no commits) and `frontend/dist` (build output). None is source.
3. `.env` now holds only comments ("no key needed"). The OpenRouter key was not copied into Episode 2, so it cannot leak from this folder.
4. `backend/check_balance.py` deleted: it only asks OpenRouter for credits and Episode 2 does not use OpenRouter.
5. README.md rewritten for Episode 2 (Ollama download link, `ollama pull qwen3.5:4b`, the new commands).
6. **Thinking off in programs 4 to 8: `init_chat_model(MODEL, temperature=0.5, reasoning=False)`.** Measured first with the prompts' plain call (thinking on): a one-sentence question took 71.2 s (3472 output tokens) vs 0.5 s with reasoning=False; 6_memory.py took 106 / 54 / 49 / 64 / 44 s per run (correct every time) vs 5.5 to 16.4 s with thinking off. 4_agent_loop and 5_tools were fine with thinking on (3.6 to 4.9 s and 10 to 13 s). Same fix as Episode 1 used. The comment on that line says "thinking off so it answers fast".
7. 5_tools.py: the file reading lives in one helper, `find_city`, which both `city_facts` and `bad_city_facts` call, so the two tools are truly identical except for the docstring (the lesson). The prompt said "a second copy of the same tool". "TOOL CALLED: yes/no" is printed for every question, not only for the bad agent.
8. 6_memory.py prints "ANSWER:" (not "Caramel AI:"), because this agent's system prompt is the plain travel assistant, not Caramel AI.
9. 7_streaming.py: in stream_mode="messages" the stream also yields the tool's result (node "tools") and empty pieces from the model's tool request. The program prints only pieces from the "model" node that have text, so the ANSWER line holds only the answer. Without the filter the line would start with "|It's always sunny in Tokyo!|".
10. **8_structured.py system prompt extended** to "You plan trips. Use the city facts tool before you answer. Then give your answer by calling the TripIdea tool." With the prompt's text, `structured_response` was None in 1 of 5 runs and 2 of 10 more runs (the model wrote a plain-text plan instead of calling the TripIdea tool, so the program crashed with AttributeError). Tried `ProviderStrategy(TripIdea)` (Ollama's JSON format): 10/10 objects, but the model never called city_facts and the budget was wrong in 9 of 10 (50, 120, 175, 527, …). The clearer system prompt: 10/10 valid TripIdea, city_facts used 10/10, budget 900 in 10/10; then 5/5 more with the final file. Auto strategy (ToolStrategy for Ollama) kept.
11. **Frontend thread function name: there is none.** `frontend/node_modules/@langchain/react/dist/use-stream.d.ts` (1.3.0) returns `threadId` (read-only) but no function that starts or switches a thread. The word `switchThread` appears only inside a comment. The way this version works: the `threadId` option plus the `onThreadId` callback (declared in `@langchain/langgraph-sdk/dist/stream/types.d.ts`, `UseStreamCommonOptions`, which use-stream.d.ts imports). App.tsx keeps `threadId` in React state, passes `onThreadId: setThreadId`, and "New visitor" calls `setThreadId(null)`: the hook clears the screen and the next message creates a new thread (checked in the hook's code, `use-stream.js` and `submit-coordinator.js`). The button is disabled while Caramel AI answers.
12. **Thread line shows the LAST eight characters, not the first eight.** Thread ids are UUID version 7: the first eight characters are a clock time and stay the same for about 65 seconds (all five server threads in the test began with 01a2617c/01a2617d). With the first eight, "New visitor" would show the same text, and the E2-7 test "the thread id has changed" would fail. The comment in App.tsx says why.
13. backend/agent.py unchanged, as instructed (thinking on, Caramel AI system prompt, get_weather only). See open issues.
14. cities.json keeps the prompt's "spring and autumn" ("autumn" is also American English; "fall" would be the more American word: owner's call).

## Runs and times (11 Dec 2026, warm model, this Mac)
Final files, 5 runs each, all exit 0:
- 4_agent_loop: 1.2 · 1.1 · 1.1 · 1.0 · 1.1 s. get_weather called with Lisbon 5/5.
- 5_tools: 4.2 · 4.3 · 4.1 · 4.0 · 3.7 s. city_facts used 10/10 with the right JSON facts. bad_city_facts ("Stuff."): tool called 2/5, skipped 3/5 (answered "Euro" from memory). With thinking on (earlier test): called 4/5, skipped 1/5.
- 6_memory: 6.6 · 7.2 · 5.5 · 14.0 · 16.4 s. Emma's second answer names Emma and Lisbon 5/5; Liam knows neither name nor destination 5/5 (also 5/5 with thinking on). No leak.
- 7_streaming: 2.0 · 1.6 · 1.5 · 1.5 · 1.6 s. STEP: model -> AIMessage, tools -> ToolMessage, model -> AIMessage 5/5; ANSWER line in pieces 5/5.
- 8_structured (final prompt): 3.1 · 2.8 · 2.7 · 2.5 · 2.8 s. Valid TripIdea 5/5, city Lisbon, budget_euro 900 (int) 5/5. (Before the prompt fix: 3.0 · 2.9 · 3.7 · 3.5 s OK, run 5 crashed after 3.2 s.)
- tsc: `npx tsc --noEmit -p tsconfig.app.json` 1.6 s, no output, exit 0.
- `uv run langgraph dev --no-browser`: API line after about 5 s, no key, no .env needed. curl: thread created, one message to "agent", answer in 6 s with get_weather. Server memory: same thread remembers Emma, a new thread does not.
- Chat screen (Playwright, Chrome headless, Vite 8.4.1): New visitor works (thread line disappears, 0 messages, next message gets a new id 47c04117 vs 6f344af5, the agent does not know the name). No console errors.
- Both servers were stopped afterwards.

## Model behavior to know before scripting (do not hide it)
- agent.py (thinking on) skipped get_weather on the first chat-screen question and invented "24°C, mostly sunny" (30.9 s, first call). Separate check, 6 runs each: thinking on used the tool 5/6 at 14.1 s per answer; reasoning=False used it 6/6 at 3.1 s.
- The 4B model adds its own "facts" around tool results. Seen in real runs: "Eurozone since 2002" in one run and "since 1999" in another; Lisbon "City of Light" (that is Paris); "tradela"; "Jeronimos Monastery in Sintra" (it is in Belém, Lisbon); "Time out of Town market" (Time Out Market); "Emma (the governess) in The Secret Garden" (Liam run 5 with thinking off: wrong, but no leak of Emma's data); in the chat screen "Download HERE AND NOW for local transportation" (an app that does not exist). Any line that reaches the video must be fact-checked or cut.

## Open issues
1. agent.py is unchanged, so the chat screen runs with thinking on: slower (about 14 s) and the tool is sometimes skipped. One-argument fix if the owner wants it: `init_chat_model(MODEL, temperature=0.5, reasoning=False)` in agent.py.
2. E2-7 test 1 in the original prompts asked for city_facts tool lines on the chat screen, but agent.py has only get_weather. PROMPTS.md (this folder) now tests the weather question instead. Putting city_facts on the chat screen would need a change in agent.py (a later block or Episode 3).
3. The Episode 2 section in episode-1-chat-agent/PROMPTS.md still describes OpenRouter (not edited: Episode 1's folder is off limits). The updated section is in this folder's PROMPTS.md.
4. The bad-description lesson is probabilistic (skipped 3/5 with thinking off). The script must say "sometimes" and show a real run where it was skipped.
5. CPU-only check (llamacpp build qwen3.5:4b-q4_K_M, num_gpu 0) not repeated for Episode 2; Episode 1 measured it.
