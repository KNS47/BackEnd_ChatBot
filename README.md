# Sila Municipality Chatbot · Backend

FastAPI service behind the Sila Municipality chatbot (frontend: [FrontEnd_ChatBot](https://github.com/KNS47/FrontEnd_ChatBot), live: https://front-end-chat-bot-sigma.vercel.app).

Staff upload the municipality's PDF documents. The backend extracts the text (with OCR for scanned pages), splits it into chunks, stores embeddings in Supabase, and answers residents' questions with Gemini using the passages it retrieves.

## Endpoints

| Method | Path | Who |
|---|---|---|
| POST | `/chat`, GET `/chat/history` | residents |
| POST | `/upload-pdf`, GET `/pdfs`, DELETE `/pdf/{filename}` | admin |
| GET | `/analytics/*` (usage, top questions, categories) | admin |
| POST | `/api/login`, `/api/logout` | admin |
| GET | `/health` | keep-alive |

## Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Environment variables: `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `GEMINI_API_KEYS` (comma separated), `ADMIN_PASSWORD`, `SESSION_SECRET`, and optionally `UPSTASH_REDIS_REST_URL` / `UPSTASH_REDIS_REST_TOKEN` for caching (falls back to memory). Deployed on Railway.
