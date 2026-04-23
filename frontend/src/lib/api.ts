import axios from "axios";
import type { ChatApiResponse, LeadPayload } from "../types/chat";

const API = axios.create({
  baseURL: "http://localhost:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

export async function sendChat(message: string, session_id?: string): Promise<ChatApiResponse> {
  const { data } = await API.post<ChatApiResponse>("/chat", { message, session_id });
  return data;
}

export async function captureLead(payload: LeadPayload): Promise<{ status: "captured"; message: string }> {
  const { data } = await API.post<{ status: "captured"; message: string }>("/lead", payload);
  return data;
}
