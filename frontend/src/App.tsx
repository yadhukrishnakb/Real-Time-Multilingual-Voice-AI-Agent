import { useEffect, useRef, useState } from "react";
import VoiceRecorder from "./components/VoiceRecorder.tsx";
import ChatBox from "./components/ChatBox.tsx";
import LanguageSelector from "./components/LanguageSelector.tsx";

type Message = {
  role: "user" | "assistant";
  text: string;
};

export default function App() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [language, setLanguage] = useState("en");
  const socketRef = useRef<WebSocket | null>(null);
  const startTimeRef = useRef<number>(0);

  // WebSocket connection (backend later)
  useEffect(() => {
    socketRef.current = new WebSocket("ws://localhost:8000/ws");

    socketRef.current.onmessage = (event) => {
      const data = JSON.parse(event.data);

      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: data.reply },
      ]);

      const latency = Date.now() - startTimeRef.current;
      console.log("Latency ms:", latency);
    };

    return () => socketRef.current?.close();
  }, []);

  const sendAudio = (audioBlob: Blob) => {
    startTimeRef.current = Date.now();

    if (!socketRef.current) return;

    socketRef.current.send(
      JSON.stringify({
        type: "audio",
        language,
        audio: audioBlob,
      })
    );

    setMessages((prev) => [
      ...prev,
      { role: "user", text: "🎤 Voice message sent..." },
    ]);
  };

  return (
    <div className="container">
      <h2>🩺 Voice AI Appointment Agent</h2>

      <LanguageSelector language={language} setLanguage={setLanguage} />

      <ChatBox messages={messages} />

      <VoiceRecorder onStop={sendAudio} />
    </div>
  );
}