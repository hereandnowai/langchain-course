# The prompt that built this chat screen

Paste this into the AI coding assistant you like, inside an empty Vite "React + TypeScript" project.

---

**Role:** You are a senior React and TypeScript developer who writes short, clear code for beginners.

**Goal:** Build a one-page chat screen for "Caramel AI", the friendly travel assistant of HERE AND NOW AI.

**Connect to:** a LangChain agent that runs on my computer at http://localhost:2024, with the assistant id "agent".
Use the `useStream` hook from `@langchain/react` to send messages and to receive the answers as they stream in.

**What the screen does:**
1. A header with the title "Caramel AI" and the subtitle "HERE AND NOW AI".
2. A list of messages: my messages on the right in a blue bubble, Caramel AI's answers on the left.
3. Caramel AI's answers are Markdown (bold, lists), so render them with `react-markdown` and `remark-gfm`.
4. When Caramel AI uses a tool, show one small gray line, for example "Used tool get_weather: It's always sunny in Lisbon!".
5. A text box and a Send button at the bottom. Enter also sends. While Caramel AI is answering, show "Caramel AI is typing…" and disable Send.

**Look:** clean and calm, white background, rounded corners, system font, works on a laptop screen.

**Rules:**
- Only these packages: react, @langchain/react, @langchain/core, react-markdown, remark-gfm.
- Keep each file under 60 lines and put a short comment on every line, in plain English.
- Files: src/App.tsx (the chat), src/Markdown.tsx (the Markdown component), src/App.css (the styles).

**Done when:** `npm run dev` opens the page, I type "What's the weather in Lisbon?", the answer streams in word by word, and the tool line appears above it.
