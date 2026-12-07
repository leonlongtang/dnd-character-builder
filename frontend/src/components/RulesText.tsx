import Markdown from "react-markdown";
import remarkGfm from "remark-gfm";

/** Rules text from Open5e, which is Markdown (bold, lists, tables). Styled by `.rules-text` in index.css. */
export default function RulesText({ text, className = "" }: { text: string; className?: string }) {
  return (
    <div className={`rules-text ${className}`}>
      {/* Open5e labels tables "Name (table)"; the table itself says that. */}
      <Markdown remarkPlugins={[remarkGfm]}>{text.replace(/ \(table\)\*\*/g, "**")}</Markdown>
    </div>
  );
}
