import { SendHorizontal, Trash2 } from "lucide-react";
import { Button } from "./ui/button";

interface Props {
  value: string;
  loading: boolean;
  onChange: (value: string) => void;
  onSubmit: () => void;
  onClear: () => void;
}

export function InputBox({ value, loading, onChange, onSubmit, onClear }: Props) {
  return (
    <div className="mt-4 flex gap-2">
      <input
        value={value}
        onChange={(e) => onChange(e.target.value)}
        onKeyDown={(e) => e.key === "Enter" && onSubmit()}
        placeholder="Type your message..."
        className="h-12 flex-1 rounded-2xl border border-white/10 bg-[#0E1117] px-4 text-zinc-100 outline-none ring-[#6C47FF] transition focus:ring-1"
      />
      <Button variant="ghost" onClick={onClear} className="h-12 px-3" aria-label="Clear chat">
        <Trash2 size={16} />
      </Button>
      <Button onClick={onSubmit} disabled={loading || !value.trim()} className="h-12 px-4">
        <SendHorizontal size={16} />
      </Button>
    </div>
  );
}
