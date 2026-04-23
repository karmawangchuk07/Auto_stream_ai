import { AnimatePresence, motion } from "framer-motion";
import { CheckCircle2 } from "lucide-react";
import { useEffect, useState } from "react";
import { captureLead } from "../lib/api";
import type { CollectedFields, PlatformOption } from "../types/chat";
import { Button } from "./ui/button";

interface Props {
  visible: boolean;
  sessionId?: string;
  defaults?: CollectedFields;
}

export function LeadForm({ visible, defaults, sessionId }: Props) {
  const [name, setName] = useState(defaults?.name ?? "");
  const [email, setEmail] = useState(defaults?.email ?? "");
  const [platform, setPlatform] = useState<PlatformOption>(
    (defaults?.platform as PlatformOption) || "YouTube",
  );
  const [saving, setSaving] = useState(false);
  const [done, setDone] = useState(false);

  useEffect(() => {
    if (!visible || done) return;
    if (defaults?.name) setName(defaults.name);
    if (defaults?.email) setEmail(defaults.email);
    if (defaults?.platform) setPlatform(defaults.platform as PlatformOption);
  }, [defaults, done, visible]);

  async function submitLead() {
    if (!name || !email || !platform || done) return;
    setSaving(true);
    try {
      await captureLead({ name, email, platform, session_id: sessionId });
      setDone(true);
    } finally {
      setSaving(false);
    }
  }

  return (
    <AnimatePresence>
      {visible && (
        <motion.div
          initial={{ opacity: 0, y: 8 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: 8 }}
          className="mt-3 rounded-2xl border border-[#10B981]/30 bg-[#0E1117] p-4"
        >
          {done ? (
            <div className="flex items-center gap-2 text-sm text-emerald-400">
              <CheckCircle2 size={16} />
              Lead captured successfully
            </div>
          ) : (
            <div className="grid gap-3">
              <input
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Name"
                disabled={saving}
                className="h-10 rounded-lg border border-white/10 bg-black/30 px-3 text-sm text-zinc-100"
              />
              <input
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="Email"
                disabled={saving}
                className="h-10 rounded-lg border border-white/10 bg-black/30 px-3 text-sm text-zinc-100"
              />
              <select
                value={platform}
                onChange={(e) => setPlatform(e.target.value as PlatformOption)}
                disabled={saving}
                className="h-10 rounded-lg border border-white/10 bg-black/30 px-3 text-sm text-zinc-100"
              >
                <option>YouTube</option>
                <option>Instagram</option>
                <option>TikTok</option>
              </select>
              <Button onClick={submitLead} disabled={saving}>
                {saving ? "Saving..." : "Submit Lead"}
              </Button>
            </div>
          )}
        </motion.div>
      )}
    </AnimatePresence>
  );
}
