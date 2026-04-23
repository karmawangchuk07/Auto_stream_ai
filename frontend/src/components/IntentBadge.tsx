import { motion } from "framer-motion";
import type { IntentType } from "../types/chat";

const styles: Record<IntentType, string> = {
  greeting: "bg-zinc-700/70 text-zinc-200 border-zinc-500/50",
  inquiry: "bg-[#6C47FF]/25 text-[#CFC4FF] border-[#6C47FF]/55",
  high_intent: "bg-[#FF5C5C]/25 text-[#FFB5B5] border-[#FF5C5C]/70 shadow-[0_0_20px_rgba(255,92,92,0.45)]",
};

export function IntentBadge({ intent }: { intent: IntentType }) {
  return (
    <motion.span
      initial={{ scale: 0.9, opacity: 0 }}
      animate={{ scale: 1, opacity: 1 }}
      transition={{ type: "spring", stiffness: 260, damping: 20 }}
      className={`mt-2 inline-flex rounded-full border px-2 py-1 text-[11px] font-semibold uppercase tracking-wide ${styles[intent]}`}
    >
      {intent.replace("_", " ")}
    </motion.span>
  );
}
