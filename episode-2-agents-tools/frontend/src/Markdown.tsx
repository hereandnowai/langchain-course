// Markdown.tsx: turns Caramel AI's Markdown text into nicely formatted text (bold, lists, links)
import ReactMarkdown from "react-markdown"; // reads Markdown and builds the matching HTML
import remarkGfm from "remark-gfm"; // adds extras such as tables and checklists

export function Markdown({ children }: { children: string }) { // a small component: give it text, get formatted text
  return (
    <div className="markdown-content"> {/* a box we can style in App.css */}
      <ReactMarkdown remarkPlugins={[remarkGfm]}>{children}</ReactMarkdown> {/* the formatted text */}
    </div>
  );
}
