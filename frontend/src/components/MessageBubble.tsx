import { Bot, UserRound } from "lucide-react";
import { motion } from "framer-motion";
import type { ChatMessage } from "../types/chat";
import { IntentBadge } from "./IntentBadge";

export function MessageBubble({ message }: { message: ChatMessage }) {
  const isUser = message.role === "user";

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className={`flex items-start gap-3 ${isUser ? "justify-end" : "justify-start"}`}
    >
      {!isUser && (
        <div className="mt-1 rounded-full border border-white/10 bg-[#0E1117] p-2">
          <Bot size={14} className="text-[#00D9A3]" />
        </div>
      )}
      <div className={`max-w-[80%] ${isUser ? "items-end" : "items-start"} flex flex-col`}>
        <div
          className={`rounded-2xl px-4 py-3 text-sm leading-relaxed shadow-lg ${
            isUser
              ? "bg-[#00D9A3] text-black shadow-[0_0_20px_rgba(0,217,163,0.2)]"
              : "border border-white/10 bg-[#0E1117] text-zinc-100"
          }`}
        >
          {message.text}
        </div>
        {!isUser && message.intent && <IntentBadge intent={message.intent} />}
      </div>
      {isUser && (
        <div className="mt-1 rounded-full border border-[#00D9A3]/50 bg-[#0A1613] p-2">
          <UserRound size={14} className="text-[#00D9A3]" />
        </div>
      )}
    </motion.div>
  );
}
