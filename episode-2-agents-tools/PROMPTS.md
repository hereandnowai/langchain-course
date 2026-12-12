# Episode 1 prompts: build every piece with an AI coding assistant

Copy one block, paste it into an AI coding assistant (in Visual Studio Code, or any AI chat that can create files), and let it do the work. Do the blocks in order. Each block builds on the files before it.

Every block tells the assistant what to make, what each file must do, how to check it, and what to report back. You do not need to know Python to use these blocks. You do need to check the result.

If the assistant stops early or skips a step, copy and paste this:

```text
You skipped a step. Go back to the steps in the last block I gave you, find the first step that is not done, do it, then continue in order. Do not change any file that the steps do not name.
```

Before you start: install Visual Studio Code, uv and Node.js (see the README), and create an OpenRouter account at https://openrouter.ai. Your key goes into the `.env` file, which block 0 creates. You type the key into `.env` yourself. Never paste your key into the AI chat.

---

## 0. Check your credits, with no model

Goal: a small program that asks OpenRouter how many credits are left. It uses no AI model, so it costs nothing to run.

Optional in class: skip this block if credits must not be shown. Block 1 creates the `.env` and `.gitignore` files if they are missing, so you can go straight from block 0's intro to block 1.

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Steps:

1. Inside the backend folder, create a file called check_balance.py. It must:
   - use only the tools that come with Python, so nothing needs installing;
   - get the key named OPENROUTER_API_KEY, first from the environment, and if it is not there, from the .env file in the project root (the folder one level above backend);
   - stop with the message "Put your real OpenRouter management key in the .env file first." if the key is missing or is still the placeholder text paste-your-management-key-here;
   - ask OpenRouter for the credits: a request to https://openrouter.ai/api/v1/credits, sent with the header Authorization: Bearer followed by the key;
   - read the answer's "data" part, which has total_credits (bought) and total_usage (used);
   - print one line with Bought, Used and Left, where Left is Bought minus Used, all in dollars with two decimals;
   - if OpenRouter answers with an error, print the status code and the message, then stop.

2. In the project root (the folder that holds README.md and the backend folder, not the backend folder itself), create a file called .env with two lines:
   - a comment line: Your secret keys. This file stays on your computer, never upload it to GitHub.
   - the line OPENROUTER_API_KEY=paste-your-management-key-here

3. In the project root, create a file called .gitignore. Put a comment line above each group. It must list:
   - .env, so Git never uploads the key;
   - __pycache__/, .venv/, node_modules/, dist/ and .langgraph_api/, which are folders that tools create and Git does not need.

4. Test it. Open a terminal in the backend folder and run: uv run check_balance.py
   With the placeholder key, it must print the message from step 1 and stop with an error. Anything else: stop and show me the output.

5. Report back: the full path of check_balance.py, .env and .gitignore, and the output of step 4. Do not print the key in your answer.
```

Note for you (do this yourself, never in the AI chat): open `.env`, replace `paste-your-management-key-here` with your real management key from https://openrouter.ai/settings/keys, save, and run `uv run check_balance.py` again. It should print Bought, Used and Left.

---

## 1. Settings: choose the model in one place

Goal: one file that holds the model name, and that loads the `.env` file so every program can read the key.

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that the file .env exists in the project root (the folder one level above backend). If it does not, create it with two lines: a comment line that says "Your secret keys. This file stays on your computer, never upload it to GitHub." and the line OPENROUTER_API_KEY=paste-your-management-key-here. Then check that the file .gitignore exists in the project root. If it does not, create it with a comment line and these lines: .env, __pycache__/, .venv/, node_modules/, dist/ and .langgraph_api/. Report whether each file already existed or was created.

Steps:

1. Create a file called backend/settings.py. It must:
   - read the .env file in the project root. Each line that has NAME=value becomes an environment variable. A value already set in the terminal wins. Skip empty lines and lines that start with #. Use only the tools that come with Python.
   - set MODEL to the text openrouter:qwen/qwen4-35b-a3b. Comment: "openrouter:" means the model is reached through OpenRouter, and qwen/qwen4-35b-a3b is Qwen 4 with 35 billion parameters and 3 billion active.
   - have one more line, commented out with #, that shows openrouter:openrouter/free. Its comment says OpenRouter then picks a free model for each request.

2. Test it. In the backend folder, run a one-line Python command that imports MODEL from settings and prints it. The output must be exactly: openrouter:qwen/qwen4-35b-a3b
   Anything else: stop and show me the output.

3. Report back: the full path of settings.py and the output of step 2.
```

---

## 2. The chat model: the three ways to call it

Each of these is a separate small program in the backend folder. Each runs on its own, so you can do one in class or all three. Use the block that matches the activity.

### 2a. invoke: one question, one whole answer

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py exists (it is made in block 1). If it does not, stop and tell me.

Steps:

1. Create backend/1a_invoke.py. Import init_chat_model from langchain.chat_models and MODEL from settings. Create the model with init_chat_model(MODEL, temperature=0.5). Comment on temperature: 0 means the answer is always the same, and a higher number means more varied answers.
   Ask the model the question "Why do parrots talk? Answer in one sentence." using the invoke method. Print the label INVOKE: followed by the plain text of the answer.
   Comment: invoke sends one question and waits for the whole answer.

2. Run it: in the backend folder, run uv run 1a_invoke.py
   Expected: one line that starts with INVOKE: and one sentence about parrots. If there is an error, stop and show me the full error. Do not change the code yet.

3. Report back: the full path of the file and the output of step 2.
```

### 2b. stream: the answer arrives piece by piece

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py exists (it is made in block 1). If it does not, stop and tell me.

Steps:

1. Create backend/1b_stream.py. Import init_chat_model from langchain.chat_models and MODEL from settings. Create the model with init_chat_model(MODEL, temperature=0.5). Comment on temperature: 0 means the answer is always the same, and a higher number means more varied answers.
   Ask the model "What color is the sky? Answer in one short sentence." using the stream method. Loop over the pieces it returns. Print each piece's text followed by a vertical bar |, without moving to a new line, and flush each print so it shows at once. Start the line with STREAM: and move to a new line at the end.
   Comment: stream gives the answer in small pieces as it is being written.

2. Run it: in the backend folder, run uv run 1b_stream.py
   Expected: one line that starts with STREAM:, then the sentence, with a | after each piece. If there is an error, stop and show me the full error.

3. Report back: the full path of the file and the output of step 2.
```

### 2c. batch: several questions at the same time

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py exists (it is made in block 1). If it does not, stop and tell me.

Steps:

1. Create backend/1c_batch.py. Import init_chat_model from langchain.chat_models and MODEL from settings. Create the model with init_chat_model(MODEL, temperature=0.5). Comment on temperature: 0 means the answer is always the same, and a higher number means more varied answers.
   Make a list of three questions, in this order:
   - "In one sentence: why do parrots have colorful feathers?"
   - "In one sentence: how do airplanes fly?"
   - "In one sentence: what is quantum computing?"
   Send the whole list at once with the batch method. Print one line per answer, each starting with BATCH:.
   Comment: batch sends all three together, and the answers come back in the same order.

2. Run it: in the backend folder, run uv run 1c_batch.py
   Expected: three lines that start with BATCH:, in the same order as the questions. If there is an error, stop and show me the full error.

3. Report back: the full path of the file and the output of step 2.
```

---

## 3. Messages: system, human, AI and tool messages

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py exists (it is made in block 1). If it does not, stop and tell me.

Steps:

1. Create backend/2_messages.py. Import init_chat_model from langchain.chat_models. Import SystemMessage, HumanMessage and AIMessage from langchain.messages. Import MODEL from settings. Create the model with init_chat_model(MODEL, temperature=0.5).

2. Build a list called conversation with four messages, oldest first:
   - a SystemMessage that says: You are a helpful assistant that translates English to French.
   - a HumanMessage that says: Translate: I love programming.
   - an AIMessage that says: J'adore la programmation. (This is an answer we write ourselves, to show the model what it said before.)
   - a HumanMessage that says: Translate: I love building applications.

3. Send the conversation list to the model with invoke. Print three lines:
   - TYPE: followed by the name of the type of the answer;
   - TEXT: followed by the answer's text;
   - USAGE: followed by the token counts, which are in the answer's usage_metadata.
   Comment: the token counts show how many pieces of text went in and came out.

4. Write the same conversation again, this time as plain dictionaries with the keys role and content. The roles are system, user, assistant and user, in that order, with the same text. Send it with invoke and print DICTS: followed by the answer's text. Comment: LangChain accepts both forms.

5. Comment every line. In your comments, explain in plain English what a system message, a human message and an AI message are.

6. Run it: in the backend folder, run uv run 2_messages.py
   Expected: TYPE: shows AIMessage, TEXT: is a French sentence, USAGE: shows input, output and total token counts, and DICTS: shows another French sentence. If there is an error, stop and show me the full error.

7. Report back: the full path of the file and the output of step 6.
```

---

## 4. Your first agent with a tool

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py exists (it is made in block 1). If it does not, stop and tell me.

Steps:

1. Create backend/3_basic_agent.py. Import create_agent from langchain.agents, init_chat_model from langchain.chat_models, and MODEL from settings.

2. Write a tool: a Python function called get_weather. It takes a city name and returns the text "It's always sunny in" followed by the city and an exclamation mark. Give it the docstring "Get weather for a given city." Comment: the model reads this docstring to know when to use the tool.

3. Build an agent with create_agent. Give it the model (from init_chat_model(MODEL, temperature=0.5)), a tools list that contains get_weather, and the system prompt "You are a helpful assistant".

4. Ask the agent "What's the weather in San Francisco?" by calling invoke with a messages list that holds one user message.

5. Print every message in the result with pretty_print, in order. Then print the content blocks of the last message, with the label FINAL:.

6. Comment every line.

7. Run it: in the backend folder, run uv run 3_basic_agent.py
   Expected output: a Human Message, an AI message that calls get_weather for San Francisco, a Tool message that says "It's always sunny in San Francisco!", a final AI message, and the FINAL: line. If there is an error, stop and show me the full error.

8. Report back: the full path of the file and the output of step 7.
```

---

## 5. The agent the chat screen talks to

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py exists (it is made in block 1), and that backend/3_basic_agent.py exists (block 4). If either is missing, stop and tell me.

Steps:

1. Create backend/agent.py. It holds the same agent and the same get_weather tool as backend/3_basic_agent.py, with these differences:
   - there is no question and no loop, because the server runs the agent for us;
   - the system prompt is exactly this text: You are Caramel AI, the friendly travel assistant of HERE AND NOW AI. Use Markdown: short paragraphs, bold for key words, bullet lists for tips.
   - the agent must be stored in a variable called agent, at the top level of the file, so the server can find it.

2. Create backend/langgraph.json. It is a JSON file with two entries:
   - "dependencies": a list with one item, ".", which means the current folder;
   - "graphs": maps the name "agent" to "./agent.py:agent", which means the variable agent in the file agent.py.
   In two plain sentences, explain what this file tells the server. Put the explanation in your report.

3. Check it: in the backend folder, run a one-line Python command that imports agent from agent.py and prints the type of agent.agent.
   Expected: CompiledStateGraph. If there is an error, stop and show me the full error.

4. Report back: the full paths of both files, the explanation from step 2, and the output of step 3.
```

---

## 6. The chat screen (React)

Goal: a one-page chat screen for Caramel AI. It talks to the agent that runs at http://localhost:2024, with the assistant id "agent".

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; keep each file under 60 lines; if a check does not give the expected result, stop and show me the output instead of guessing.

Steps:

1. In the project root (not in backend), create a React project called frontend with Vite. Choose the React template with TypeScript, and answer no questions. If a folder called frontend already exists, stop and tell me. Do not delete it.

2. Go into the frontend folder and install the project's packages. Then install these four packages, and no others: @langchain/react, @langchain/core, react-markdown and remark-gfm.

3. Write src/App.tsx, the chat screen. It must:
   - use the hook useStream from @langchain/react, connected to http://localhost:2024 with the assistant id "agent";
   - show a header with the title "Caramel AI" and the smaller subtitle "HERE AND NOW AI";
   - show the messages in order, oldest first: my messages as blue bubbles on the right, and Caramel AI's answers as light gray bubbles on the left, shown with the Markdown component from src/Markdown.tsx;
   - when a tool was used, show one small gray line such as "Used tool get_weather: It's always sunny in Lisbon!";
   - skip any AI message that only asks for a tool and has no text;
   - have a text box and a Send button at the bottom. Pressing Enter also sends. Empty text is not sent. A new message is not sent while Caramel AI is still answering. The text box is cleared after each send;
   - while Caramel AI is answering, show the line "Caramel AI is typing..." and disable the Send button.

4. Write src/Markdown.tsx. It is a small component that takes a piece of text and shows it formatted, using react-markdown with the remark-gfm plugin.

5. Write src/App.css, the styles. Use a white page, a centered column at most 760 pixels wide that fills the height of the screen, the system font, rounded bubbles, blue for my messages and the Send button, and light gray for Caramel AI's answers.

6. In index.html, set the page title to: Caramel AI · HERE AND NOW AI

7. Comment every line of every file in plain English.

8. Check it: in the frontend folder, run npx tsc --noEmit -p tsconfig.app.json
   Expected: no output and no errors. If there are errors, stop and show me them.

9. Start the screen with npm run dev. Leave it running.

10. Report back: the full paths of the files you wrote, the output of step 8, and the address that npm run dev printed (usually http://localhost:5173).
```

---

## 7. Run both parts and test the whole path

You need two terminals open at the same time. The assistant cannot open your browser, so use this list yourself and tell the assistant what you see if something is wrong.

Terminal 1, the agent server:

```text
1. Go into the backend folder and run: uv run langgraph dev --no-browser
2. Expected: a line that shows API: http://127.0.0.1:2024. Ignore any line that talks about Studio or LangSmith, because this course does not use them.
3. Leave this terminal running.
```

Terminal 2, the chat screen:

```text
1. Go into the frontend folder and run: npm run dev
2. Open the Local address it prints (usually http://localhost:5173) in Chrome.
```

The test, typed into the chat screen:

```text
What's the weather in Lisbon? And give me two tips for a first visit.
```

Expected: first a small gray line, "Used tool get_weather: It's always sunny in Lisbon!", then Caramel AI's answer. The answer has bold words and a bullet list. The text appears while the Send button is disabled.

If something fails, stop, copy the error from the terminal or the browser, and use block 8.

---

## 8. If something breaks: the fixing prompt

```text
I am learning LangChain with Python and a React chat screen. The model is reached through OpenRouter. Something is not working.

Here is the error: [paste the full error message here]
The file it came from: [paste the file name here]
The command I ran: [paste the command here]

Never paste my API key. If you see a key anywhere in what I pasted, stop and tell me.

Then do these steps:

1. Explain in two plain sentences what the error means.
2. Name the file and the line the error points to.
3. Make the smallest change in that one file that fixes the error. Comment every line of the changed file in plain English.
4. Change no other file. If another file must change too, say which one and why, and wait for my OK.
5. Tell me the exact command to run again to check the fix.
```

---

# Episode 2: agents, tools, memory, streaming and structured output

Episode 2 of the LangChain Full Course continues the Episode 1 chat screen, Caramel AI. Do the Episode 2 blocks in order, after Episode 1 works. Each block builds on the files before it.

From Episode 2 on, the model runs on your own laptop with Ollama. You need no account and no key. Before block E2-0, install Ollama from https://ollama.com/download, then open a terminal and run: ollama pull qwen3.5:4b (about 4 GB, once). Check it with: ollama list. The model qwen3.5:4b must be in the list.

Every block carries its own rules, so you can paste one block at a time.

---

### E2-0. Make the Episode 2 folder and switch to Ollama

```text
Your project folder is episode-1-chat-agent. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Goal: make a new folder for Episode 2 that starts exactly where Episode 1 ended, and switch it to a model that runs on my laptop with Ollama. Episode 1 must stay unchanged.

Steps:

1. Go to the folder tutorials/langchain-course, and make a copy of the folder episode-1-chat-agent called episode-2-agents-tools. Copy everything, including the .gitignore file, but leave out the folders .venv, node_modules, __pycache__, .langgraph_api, dist and backend/.git. They are made by tools and are not our code.

2. In the new folder, replace the content of the .env file with two comment lines: "Your secret keys go here. This file stays on your computer, never upload it to GitHub." and "Episode 2 runs the model on your own laptop with Ollama, so no key is needed." Never copy or print my old key.

3. In the new folder's backend folder, delete check_balance.py. It only works with OpenRouter.

4. In the new folder's backend folder, run these three commands, one after the other:
   uv sync
   uv add langchain-ollama
   uv remove langchain-openrouter

5. In the new folder's backend/settings.py, keep the part that loads the .env file. Change the first comment so it says Episode 2. Replace the model lines with these two lines, each with its comment:
   MODEL = "ollama:qwen3.5:4b"  (comment: Qwen 3.5, 4 billion parameters, running on your own laptop with Ollama, no key needed)
   # MODEL = "ollama:orcarouter/Qwen4-35B-A3B-abliterated:mix-31g"  (comment: optional, a much bigger model, only if your computer has the memory for it, about 30 GB)

6. In the new folder's frontend folder, run: npm install

7. Check it: in the new folder's backend folder, run a one-line Python command with uv run python -c that imports agent from agent.py and prints the type name of agent.agent. Expected: CompiledStateGraph. If there is an error, stop and show me the full error.

8. Report back: the full path of the new folder, the dependencies in backend/pyproject.toml, the output of step 7, and the list of the files in the backend folder.
```

---

### E2-1. The agent loop: how an agent thinks, step by step

```text
Your project folder is episode-2-agents-tools. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py and backend/agent.py exist. If either is missing, stop and tell me.

Steps:

1. Create backend/4_agent_loop.py. At the top of the file, in comments, draw a short picture of the loop with arrows, in plain text: the question goes to the model, the model either answers or asks for a tool, the tool runs and gives its result, and the result goes back to the model, which answers. Then write the code below it.

2. The code: import create_agent from langchain.agents, init_chat_model from langchain.chat_models, and MODEL from settings. Write a tool called get_weather that takes a city name and returns the text "It's always sunny in" followed by the city and an exclamation mark. Give it the docstring "Get weather for a given city." Build the agent with create_agent, using the model from init_chat_model(MODEL, temperature=0.5, reasoning=False), the tools list with get_weather, and the system prompt "You are a helpful assistant". Comment on reasoning=False: thinking off, so the small model answers in seconds instead of minutes.

3. Ask the agent "What's the weather in Lisbon?" by calling invoke with a messages list that holds one user message. Then go through the messages in the result, one per line. For each message, print one of these labels, followed by what it holds: QUESTION (the user message), MODEL ASKS FOR TOOL (an AI message with tool calls: print the tool's name and its input), TOOL ANSWER (the tool's text), FINAL ANSWER (an AI message without tool calls).

4. Comment every line. In your comments, explain in plain English what the model decides, what the tool does, and when the loop stops.

5. Run it: in the backend folder, run uv run 4_agent_loop.py
   Expected: a QUESTION line, a MODEL ASKS FOR TOOL line that names get_weather with Lisbon, a TOOL ANSWER line that says "It's always sunny in Lisbon!", and a FINAL ANSWER line. If there is an error, stop and show me the full error.

6. Report back: the full path of the file, and the output of step 5.
```

---

### E2-2. Real tools: a tool that reads our own data, and why descriptions matter

```text
Your project folder is episode-2-agents-tools. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py exists and that backend/4_agent_loop.py exists. If either is missing, stop and tell me.

Steps:

1. Create the file backend/tools_data/cities.json. It is a JSON list with three cities, in this order: Lisbon, Paris and Tokyo. Each city has four fields: name, best_season, currency and language. Use these facts:
   - Lisbon: best season spring and autumn, currency euro, language Portuguese.
   - Paris: best season spring and autumn, currency euro, language French.
   - Tokyo: best season spring and autumn, currency Japanese yen, language Japanese.
   JSON files cannot hold comments, so do not add any. Explain the file in your report.

2. Create backend/5_tools.py. Import the json module, Path from pathlib, the tool decorator from langchain.tools, create_agent from langchain.agents, init_chat_model from langchain.chat_models, and MODEL from settings.

3. Find the data file from the location of 5_tools.py, not from the terminal's folder: the folder of this file, then tools_data, then cities.json. Write a helper function called find_city that takes a city name, reads the file, looks for the city with the same name, ignoring capital letters, and returns its best season, currency and language as one sentence. If the city is not in the file, it returns the text "I have no facts for that city."

4. Write a function called city_facts that takes a city name and returns find_city for that name. Decorate it with @tool. Give it this docstring: "Look up the best season, currency and language for one of our cities: Lisbon, Paris or Tokyo." Comment on the docstring line: the model reads this text to decide when to use the tool and what to pass it.

5. Write a function called ask that takes an agent and a question. It prints the question, runs the agent, prints the name and the answer of every tool that ran, prints the final answer, and prints the line TOOL CALLED: yes or TOOL CALLED: no.

6. Build an agent with create_agent, using the model from init_chat_model(MODEL, temperature=0.5, reasoning=False), tools=[city_facts], and the system prompt "You are a helpful travel assistant." Ask it two questions, one after the other: "What currency do they use in Lisbon?" and "What is the best time to visit Tokyo?".

7. Lesson on descriptions. Below that, make a second tool, named bad_city_facts, that also returns find_city for the city, with the docstring "Stuff." So the two tools are the same in every way except the description. Make a second agent, the same as the first, with only bad_city_facts, and ask it "What currency do they use in Lisbon?". Comment: a vague description makes the model guess when to use a tool.

8. Comment every line. Keep the file under 60 lines.

9. Run it: in the backend folder, run uv run 5_tools.py
   Expected: the two questions with city_facts used and the right answers from the JSON file. For the bad description, the model often skips the tool and answers from its own memory (TOOL CALLED: no), but not every time. Run the file three times and report what really happened each time, even if the model did use the tool. Do not change the lesson to match an expected result.

10. Report back: the full paths of the files, and the output of the three runs of step 9.
```

---

### E2-3. Memory per visitor: each visitor has their own notebook

```text
Your project folder is episode-2-agents-tools. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py exists. If it does not, stop and tell me.

Steps:

1. Create backend/6_memory.py. Import create_agent from langchain.agents, init_chat_model from langchain.chat_models, InMemorySaver from langgraph.checkpoint.memory, and MODEL from settings.

2. Build an agent with create_agent, using the model from init_chat_model(MODEL, temperature=0.5, reasoning=False), an empty tools list, the system prompt "You are a helpful travel assistant.", and a checkpointer set to a new InMemorySaver(). Comment on the checkpointer: it saves the conversation after every step, so the agent can remember it.

3. Make two visitors, Emma and Liam. Each visitor has a thread id, which is the name of their notebook: "emma" and "liam". Every call to the agent must pass the thread id in its config, under configurable, as thread_id.

4. Run these questions in order, and print each one with the visitor's name in front, then the answer on the next line with the label ANSWER:
   - Emma: "My name is Emma. I want to visit Lisbon."
   - Emma: "What is my name, and where do I want to go?"
   - Liam: "What is my name?"
   - Liam: "Where does Emma want to go?"

5. Comment every line. Explain in plain English why Liam's notebook must not show Emma's conversation.

6. Run it: in the backend folder, run uv run 6_memory.py
   Expected: Emma's second answer names Emma and Lisbon. Liam's answers do not know Emma's name or where she wants to go. If Liam's answers do know, stop and show me the output. That would be a serious bug.

7. Report back: the full path of the file, and the output of step 6.
```

---

### E2-4. Streaming: watch the agent work, step by step and piece by piece

```text
Your project folder is episode-2-agents-tools. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py exists. If it does not, stop and tell me.

Steps:

1. Create backend/7_streaming.py. Import create_agent from langchain.agents, init_chat_model from langchain.chat_models, the tool decorator from langchain.tools, and MODEL from settings.

2. Write a tool called get_weather that takes a city name and returns the text "It's always sunny in" followed by the city and an exclamation mark. Give it the docstring "Get weather for a given city." Build the agent with create_agent, using the model from init_chat_model(MODEL, temperature=0.5, reasoning=False), the tools list with get_weather, and the system prompt "You are a helpful assistant".

3. First, stream the steps. Call agent.stream with the message "What's the weather in Paris?", using stream_mode="updates". For each update, print the step name and, if it holds messages, the type of the last message. Print each line with the label STEP:. Comment: updates shows the agent's steps, one at a time, as each one finishes.

4. Second, stream the answer piece by piece. Call agent.stream with the message "What's the weather in Tokyo?", using stream_mode="messages". Each item it yields is a pair, a piece and some details about it. This stream also carries the tool's result and some empty pieces, so print only the pieces whose details say they come from the "model" step (the details key langgraph_node) and that have text. Print the text of each such piece, followed by a vertical bar |, without moving to a new line, and flush each print. Start the line with ANSWER: and finish it with a new line at the end. Comment: messages shows the answer as it is written, piece by piece.

5. Comment every line.

6. Run it: in the backend folder, run uv run 7_streaming.py
   Expected: three STEP: lines (model, then tools, then model again), then one ANSWER: line whose text appears in pieces separated by |. If a piece of the answer is missing, or the output is an error, stop and show me the output.

7. Report back: the full path of the file, and the output of step 6.
```

---

### E2-5. Structured output: a trip idea as a real object, not free text

```text
Your project folder is episode-2-agents-tools. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that backend/settings.py and backend/5_tools.py exist. If either is missing, stop and tell me.

Steps:

1. Create backend/8_structured.py. Import the json module, Path from pathlib, BaseModel from pydantic, create_agent from langchain.agents, init_chat_model from langchain.chat_models, the tool decorator from langchain.tools, and MODEL from settings. Write the city_facts tool in this file, with the same name, the same docstring and the same behavior as in backend/5_tools.py (it reads tools_data/cities.json from the location of this file). Do not change 5_tools.py.

2. Describe the shape of a trip idea as a class called TripIdea, based on BaseModel, with four fields:
   - city: text
   - best_month: text
   - budget_euro: a whole number
   - activities: a list of text
   Comment on each field in plain English.

3. Build an agent with create_agent, using the model from init_chat_model(MODEL, temperature=0.5, reasoning=False), tools=[city_facts], response_format=TripIdea, and the system prompt "You plan trips. Use the city facts tool before you answer. Then give your answer by calling the TripIdea tool." Comment: the last sentence tells the model how to hand in its answer; without it, a small model sometimes writes a plain-text plan and the object stays empty.

4. Ask the agent "Plan a three-day trip to Lisbon for a budget of 900 euros." Then take the result's value stored under structured_response. Print the label TRIP, then the trip's four fields, one per line. Then print the same trip as JSON text, with the label JSON:.

5. Comment every line. Explain in plain English what it means that the answer is an object with fixed fields, and not only a sentence.

6. Run it: in the backend folder, run uv run 8_structured.py
   Expected: the TRIP fields with city Lisbon and a budget of 900, a list of activities, and the same data as JSON. If there is an error, stop and show me the full error.

7. Report back: the full path of the file, and the output of step 6.
```

---

### E2-6. Caramel AI on the chat screen: a new visitor, and the agent remembers

```text
Your project folder is episode-2-agents-tools. Follow these rules: work only in the files the steps name; put a short plain-English comment at the end of every line of code; do not put explanations or code fences inside a file; if a check does not give the expected result, stop and show me the output instead of guessing.

Before you start: check that frontend/src/App.tsx and backend/agent.py exist. If either is missing, stop and tell me.

Goal: the chat screen starts a new visitor when the visitor asks for one, and the server keeps each visitor's conversation.

Steps:

1. Do not change backend/agent.py. The LangGraph server keeps each conversation (thread) for us, so the agent needs no checkpointer of its own. Say this in your report.

2. Read the installed package's type file, frontend/node_modules/@langchain/react/dist/use-stream.d.ts, and the option types it imports from @langchain/langgraph-sdk. Use only names written in those files, and do not guess. In version 1.3.0, the hook returns threadId but has no function that starts a new thread; a new thread is started through the hook's threadId option and its onThreadId callback. Report which names you found.

3. In frontend/src/App.tsx, keep the thread id in React state, starting at null. Pass it to useStream as threadId, and pass the state's setter as onThreadId, so the screen always knows the visitor's thread.

4. Add a button called "New visitor" in the header, next to the title. When the visitor presses it, set the thread id back to null: the old messages are no longer shown, and the next message starts a new thread, so the agent does not know the old conversation. Disable the button while Caramel AI is answering. Comment on the button in plain English.

5. Show the current thread's short id under the subtitle, in small gray text, with the words "Visitor thread:" followed by the LAST eight characters of the hook's threadId. Comment why: the first eight characters of these ids are a clock time and look the same for about a minute. If threadId is empty, show nothing.

6. Add the styles for the button and the small gray text to frontend/src/App.css. Keep the rest of the screen as it is from Episode 1. Keep each file under 60 lines. If App.tsx goes over 60 lines, split the button into a small component in its own file, and say so in your report.

7. Comment every line of every changed file in plain English.

8. Check it: in the frontend folder, run npx tsc --noEmit -p tsconfig.app.json
   Expected: no output and no errors. If there are errors, stop and show me them.

9. Report back: the full paths of the files you changed, the names you used from the type files, and the output of step 8.
```

---

### E2-7. Run Episode 2 and test the whole path

You need Ollama running (it starts by itself after installing; check with: ollama list) and two terminals open at the same time. The assistant cannot open your browser, so use this list yourself and tell the assistant what you see if something is wrong.

Terminal 1, the agent server:

```text
1. Go into the episode-2-agents-tools folder, then the backend folder, and run: uv run langgraph dev --no-browser
2. Expected: a line that shows API: http://127.0.0.1:2024. Ignore any line that talks about Studio or LangSmith, because this course does not use them.
3. Leave this terminal running.
```

Terminal 2, the chat screen:

```text
1. Go into the episode-2-agents-tools folder, then the frontend folder, and run: npm run dev
2. Open the Local address it prints (usually http://localhost:5173) in Chrome.
```

The tests, typed into the chat screen, in this order:

```text
1. Type: What's the weather in Lisbon?
   Expected: a gray tool line for get_weather, then Caramel AI's answer. A "Visitor thread:" line appears under the subtitle. The chat screen still uses agent.py from Episode 1, which knows only get_weather; city_facts lives in 5_tools.py.

2. Type: My name is Emma, and I want to plan a three-day trip to Lisbon for 900 euros.
   Then type: What is my name?
   Expected: Caramel AI remembers Emma in the same visitor thread. The thread line has not changed.

3. Press "New visitor". The messages and the thread line disappear. Type: What is my name?
   Expected: Caramel AI does not know the name. A new thread line appears, with different characters.
```

If something fails, stop, copy the error from the terminal or the browser, and use block 8 from the top of this file (the model is now reached through Ollama, not OpenRouter, and there is no key to protect).

---

### E2-8. Today you built

```text
Your project folder is episode-2-agents-tools. Follow these rules: do not change any file; put your answer in plain English, in the order below.

Write a short summary for a beginner, in five parts, one for each block of Episode 2:
1. The agent loop: what the model decides and what the tool does.
2. Real tools: how a tool reads our data, and why the description matters.
3. Memory per visitor: what a thread id is, and why Liam's notebook is separate.
4. Streaming: the difference between steps and pieces of the answer.
5. Structured output: what a fixed object gives us that a plain sentence does not.

Then list the files that Episode 2 added, with their full paths, and say which parts of the course Episode 3 will continue from.
```
