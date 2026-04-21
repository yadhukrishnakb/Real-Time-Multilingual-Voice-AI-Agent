type Message = {
  role: "user" | "assistant";
  text: string;
};

export default function ChatBox({ messages }: { messages: Message[] }) {
  return (
    <div className="chatbox">
      {messages.map((msg, i) => (
        <div
          key={i}
          className={msg.role === "user" ? "userMsg" : "botMsg"}
        >
          {msg.text}
        </div>
      ))}
    </div>
  );
}