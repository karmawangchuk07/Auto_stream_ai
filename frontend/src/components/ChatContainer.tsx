import { useEffect, useMemo, useRef, useState } from "react";
import { sendChat } from "../lib/api";
import { makeId } from "../lib/utils";
import type { ChatMessage, CollectedFields } from "../types/chat";
import { InputBox } from "./InputBox";
import { LeadForm } from "./LeadForm";
import { MessageBubble } from "./MessageBubble";
import { TypingIndicator } from "./TypingIndicator";

const SESSION_KEY = "servicehive_session_id";
const CHAT_KEY = "servicehive_chat_history";

export function ChatContainer() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [draft, setDraft] = useState("");
  const [loading, setLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string | undefined>(localStorage.getItem(SESSION_KEY) || undefined);
  const [leadRequired, setLeadRequired] = useState(false);
  const [collectedFields, setCollectedFields] = useState<CollectedFields>({});
  const viewportRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const saved = localStorage.getItem(CHAT_KEY);
    if (saved) setMessages(JSON.parse(saved));
  }, []);

  useEffect(() => {
    localStorage.setItem(CHAT_KEY, JSON.stringify(messages));
    viewportRef.current?.scrollTo({ top: viewportRef.current.scrollHeight, behavior: "smooth" });
  }, [messages]);

  const placeholder = useMemo(
    () => (messages.length ? "Continue the conversation..." : "Ask about plans, features, or onboarding..."),
    [messages.length],
  );

  async function onSend() {
    const text = draft.trim();
    if (!text || loading) return;

    setMessages((prev) => [...prev, { id: makeId("u"), role: "user", text }]);
    setDraft("");
    setLoading(true);

    try {
      const response = await sendChat(text, sessionId);
      localStorage.setItem(SESSION_KEY, response.session_id);
      setSessionId(response.session_id);
      setLeadRequired(response.lead_required);
      setCollectedFields(response.collected_fields);
      setMessages((prev) => [
        ...prev,
        {
          id: makeId("ai"),
          role: "ai",
          text: response.reply,
          intent: response.intent,
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  function clearChat() {
    setMessages([]);
    setCollectedFields({});
    setLeadRequired(false);
    localStorage.removeItem(CHAT_KEY);
  }

  return (
    <div className="mx-auto flex h-screen w-full max-w-[900px] flex-col px-4 py-6">
      <div
        ref={viewportRef}
        className="flex-1 space-y-4 overflow-y-auto rounded-3xl border border-white/10 bg-[#0E1117]/85 p-4 shadow-2xl"
      >
        {messages.length === 0 && (
          <p className="text-center font-mono text-xs tracking-wide text-zinc-500">AI Conversation Command Center</p>
        )}
        {messages.map((msg) => (
          <MessageBubble key={msg.id} message={msg} />
        ))}
        {loading && <TypingIndicator />}
        <LeadForm visible={leadRequired} defaults={collectedFields} sessionId={sessionId} />
      </div>
      <InputBox value={draft} loading={loading} onChange={setDraft} onSubmit={onSend} onClear={clearChat} />
      <p className="mt-2 px-1 font-mono text-xs text-zinc-500">{placeholder}</p>
    </div>
  );
}
