"""
Configuration — LLM initialization and constants (Groq version).
"""

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# ── Load API Key ─────────────────────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found in environment. "
        "Create a .env file with: GROQ_API_KEY=your_key_here\n"
        "Get a key at: https://console.groq.com/keys"
    )

# ── Initialize LLM ───────────────────────────────────────────────────────────
llm = ChatGroq(
    model="llama-3.1-8b-instant" , # ✅ best free + fast model
    temperature=0.3,
    api_key=GROQ_API_KEY
)

# ── Constants ───────────────────────────────────────────────────────────────
MAX_HISTORY_TURNS = 6