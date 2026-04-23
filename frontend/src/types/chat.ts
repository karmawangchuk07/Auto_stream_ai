export type IntentType = "greeting" | "inquiry" | "high_intent";

export type PlatformOption = "YouTube" | "Instagram" | "TikTok";

export interface CollectedFields {
  name?: string | null;
  email?: string | null;
  platform?: string | null;
}

export interface ChatApiResponse {
  reply: string;
  intent: IntentType;
  lead_required: boolean;
  session_id: string;
  collected_fields: CollectedFields;
}

export interface ChatMessage {
  id: string;
  role: "user" | "ai";
  text: string;
  intent?: IntentType;
}

export interface LeadPayload {
  name: string;
  email: string;
  platform: PlatformOption;
  session_id?: string;
}
