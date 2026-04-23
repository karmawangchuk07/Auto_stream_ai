# ServiceHive - AI Conversation Command Center

Dark-first full-stack AI chat system with intent detection and lead capture.

## Project Structure

```text
serviceHive/
├─ backend/
│  ├─ main.py            # FastAPI app (/chat, /lead, /health)
│  ├─ graph.py           # LangGraph workflow
│  ├─ config.py          # LLM configuration
│  ├─ intent.py          # intent classifier
│  ├─ knowledge_base.py  # retrieval context
│  ├─ lead_capture.py    # lead capture tool
│  ├─ state.py           # typed state model
│  ├─ session_store.py   # in-memory session store
│  ├─ schemas.py         # API request/response schemas
│  └─ cli_main.py        # optional CLI runner
├─ frontend/
│  ├─ src/
│  │  ├─ pages/          # Landing + Chat routes
│  │  ├─ components/     # Chat UI components
│  │  ├─ lib/api.ts      # Axios API integration
│  │  └─ ...
│  └─ ...
├─ requirements.txt
└─ README.md
```

## Features

- React + TypeScript + Vite frontend with dark precision UI
- FastAPI backend with real API integration (no frontend mock responses)
- Intent-aware AI chat (`greeting`, `inquiry`, `high_intent`)
- Inline lead capture flow with prefilled fields
- Session-aware conversations via `session_id`
- Framer Motion animations for messages, typing, lead form, and intent badges

## API Contract

Base URL: `http://localhost:8000`

### `POST /chat`

Request:

```json
{
  "message": "user input",
  "session_id": "optional-session-id"
}
```

Response:

```json
{
  "reply": "...",
  "intent": "greeting | inquiry | high_intent",
  "lead_required": true,
  "session_id": "...",
  "collected_fields": {
    "name": "optional",
    "email": "optional",
    "platform": "optional"
  }
}
```

### `POST /lead`

Request:

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "platform": "YouTube",
  "session_id": "optional-session-id"
}
```

Response:

```json
{
  "status": "captured",
  "message": "Lead captured successfully"
}
```

## Setup

### 1) Backend

Create `.env` in project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run API server:

```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

### 2) Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend dev server: `http://localhost:5173`

## Verification Commands

Backend syntax check:

```bash
python -m compileall backend
```

Frontend production build check:

```bash
cd frontend
npm run build
```

## Notes

- All backend source code is inside `backend/`.
- All frontend source code is inside `frontend/`.
- Backend CORS is configured for `http://localhost:5173`.
- `session_id` is stored in browser localStorage by the frontend.
