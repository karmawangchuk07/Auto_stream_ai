import { motion } from "framer-motion";

export function TypingIndicator() {
  return (
    <div className="mt-3 inline-flex items-center gap-2 rounded-2xl border border-white/10 bg-[#0E1117] px-4 py-2 text-sm text-zinc-300">
      AI is thinking
      <div className="flex items-center gap-1">
        {[0, 1, 2].map((dot) => (
          <motion.span
            key={dot}
            className="h-1.5 w-1.5 rounded-full bg-[#00D9A3]"
            animate={{ scale: [0.8, 1.2, 0.8], opacity: [0.4, 1, 0.4] }}
            transition={{ duration: 1, repeat: Infinity, delay: dot * 0.15 }}
          />
        ))}
      </div>
    </div>
  );
}
