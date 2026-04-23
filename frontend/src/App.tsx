import { Moon, Sun } from "lucide-react";
import { useEffect, useState } from "react";
import { Navigate, Route, Routes } from "react-router-dom";
import { LandingPage } from "./pages/LandingPage";
import { ChatPage } from "./pages/ChatPage";

function ThemeToggle() {
  const [isLight, setIsLight] = useState(false);

  useEffect(() => {
    document.body.classList.toggle("light", isLight);
  }, [isLight]);

  return (
    <button
      onClick={() => setIsLight((v) => !v)}
      className="fixed right-5 top-5 z-20 rounded-full border border-white/10 bg-[#0E1117] p-2 text-zinc-200"
      aria-label="Toggle theme"
    >
      {isLight ? <Sun size={16} /> : <Moon size={16} />}
    </button>
  );
}

export default function App() {
  return (
    <div className="relative min-h-screen bg-bg-primary text-zinc-100">
      <div className="pointer-events-none fixed inset-0 bg-dot-grid opacity-[0.03]" />
      <ThemeToggle />
      <Routes>
        <Route path="/" element={<LandingPage />} />
        <Route path="/chat" element={<ChatPage />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </div>
  );
}
