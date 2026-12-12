// App.tsx: the Caramel AI chat screen, connected to our LangChain agent
import { useState } from "react"; // remembers what is typed in the text box
import { useStream } from "@langchain/react"; // the LangChain hook that talks to our agent
import { AIMessage, HumanMessage, ToolMessage } from "@langchain/core/messages"; // the message types
import { Markdown } from "./Markdown"; // our Markdown component
import "./App.css"; // the styles

export default function App() {
  const [text, setText] = useState(""); // the text box starts empty
  const [threadId, setThreadId] = useState<string | null>(null); // this visitor's thread (notebook) id, null = start a new one
  const stream = useStream({ apiUrl: "http://localhost:2024", assistantId: "agent", threadId, onThreadId: setThreadId }); // connect to the agent, in this visitor's thread

  function send() { // runs when we press Send or Enter
    if (!text.trim() || stream.isLoading) return; // ignore empty text, or a second send while answering
    stream.submit({ messages: [{ type: "human", content: text }] }); // send our message to the agent
    setText(""); // clear the text box
  }

  return (
    <div className="app"> {/* the whole page */}
      <header> {/* the top bar */}
        <div className="title"><h1>Caramel AI</h1> {/* the title */}
          <button onClick={() => setThreadId(null)} disabled={stream.isLoading}>New visitor</button> {/* forget this thread: the next message starts a new, empty notebook */}
        </div>
        <p>HERE AND NOW AI</p> {/* the subtitle */}
        {stream.threadId && <small>Visitor thread: {stream.threadId.slice(-8)}</small>} {/* the last 8 characters of the thread id (the first 8 are a clock time and look alike) */}
      </header>
      <main> {/* the list of messages */}
        {stream.messages.map((msg, i) => { // go through every message, oldest first
          if (HumanMessage.isInstance(msg)) return <div key={msg.id ?? i} className="human">{msg.text}</div>; // my message: blue bubble on the right
          if (ToolMessage.isInstance(msg)) return <div key={msg.id ?? i} className="tool">Used tool {msg.name}: {msg.text}</div>; // a tool result: small gray line
          if (AIMessage.isInstance(msg) && msg.text) return <div key={msg.id ?? i} className="ai"><Markdown>{msg.text}</Markdown></div>; // Caramel AI's answer, formatted
          return null; // anything else (an AI message that only asks for a tool) is not shown
        })}
        {stream.isLoading && <div className="typing">Caramel AI is typing…</div>} {/* shown while the answer is coming */}
      </main>
      <footer> {/* the text box and the button */}
        <input value={text} onChange={(e) => setText(e.target.value)} onKeyDown={(e) => e.key === "Enter" && send()} placeholder="Ask Caramel AI about your trip…" /> {/* type here, Enter sends */}
        <button onClick={send} disabled={stream.isLoading}>Send</button> {/* disabled while Caramel AI answers */}
      </footer>
    </div>
  );
}
