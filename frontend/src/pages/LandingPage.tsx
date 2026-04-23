import { motion } from "framer-motion";
import { Link } from "react-router-dom";
import { Button } from "../components/ui/button";

const words = "Turn Conversations Into Customers - Automatically".split(" ");
const nodes = ["User Message", "AI Agent", "Intent Detection", "Lead Capture"];

export function LandingPage() {
  return (
    <div className="relative min-h-screen overflow-hidden px-6 py-16">
      <div className="mx-auto grid w-full max-w-6xl gap-10 lg:grid-cols-2">
        <section className="space-y-6">
          <h1 className="font-heading text-5xl leading-tight text-white">
            {words.map((word, index) => (
              <motion.span
                key={`${word}-${index}`}
                className="mr-3 inline-block"
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.07, duration: 0.35 }}
              >
                {word}
              </motion.span>
            ))}
          </h1>
          <p className="max-w-xl text-zinc-300">
            AI agents that talk, understand intent, and convert users into leads.
          </p>
          <Link to="/chat">
            <Button className="mt-2">Start Chatting</Button>
          </Link>
          <div className="grid grid-cols-3 gap-3 pt-8">
            {["3x Higher Conversion", "Instant Replies", "24/7 AI Agents"].map((stat) => (
              <div key={stat} className="rounded-xl border border-white/10 bg-[#0E1117] p-3 text-sm text-zinc-200">
                {stat}
              </div>
            ))}
          </div>
        </section>

        <section className="rounded-3xl border border-white/10 bg-[#0E1117]/90 p-6">
          <h2 className="mb-6 font-heading text-xl text-[#6C47FF]">Conversation Pipeline</h2>
          <div className="relative space-y-8">
            <svg className="absolute left-5 top-5 h-[80%] w-12" viewBox="0 0 40 300">
              <motion.path
                d="M20 0 L20 280"
                stroke="#6C47FF"
                strokeWidth="2"
                strokeDasharray="6 6"
                initial={{ pathLength: 0 }}
                animate={{ pathLength: 1 }}
                transition={{ duration: 1.2 }}
              />
            </svg>
            {nodes.map((node, index) => (
              <motion.div
                key={node}
                className="relative ml-12 rounded-xl border border-white/10 bg-[#080A0F] p-3 text-sm text-zinc-200"
                initial={{ opacity: 0.5 }}
                animate={{ opacity: [0.5, 1, 0.5] }}
                transition={{ repeat: Infinity, duration: 2.2, delay: index * 0.35 }}
              >
                <span className="absolute -left-10 top-1/2 h-3 w-3 -translate-y-1/2 rounded-full bg-[#00D9A3] shadow-[0_0_12px_rgba(0,217,163,0.7)]" />
                {node}
              </motion.div>
            ))}
          </div>
        </section>
      </div>
    </div>
  );
}
