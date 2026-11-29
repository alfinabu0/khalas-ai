# Khalas AI

Goal: a bilingual (English/Gulf Arabic) AI agent for WhatsApp and Telegram that automates lead qualification, quoting and booking for UAE business setup firms.

Currently in early development. Only the API skeleton exists so far.

## Status

**Milestone 0:** FastAPI skeleton with `GET /health`, `POST /messages` (echoes the message and counts messages per sender and channel, in memory) and a pytest suite.

## Quick start

Prerequisites: [uv](https://docs.astral.sh/uv/) (it installs Python 3.12 for you).

1. Install dependencies:

   ```bash
   uv sync
   ```

2. Start the server:

   ```bash
   uv run uvicorn khalas_ai.main:app --reload
   ```

3. Open the interactive API docs at http://127.0.0.1:8000/docs

Try it:

```bash
curl -X POST http://127.0.0.1:8000/messages \
  -H "Content-Type: application/json" \
  -d '{"sender_id": "alice", "text": "hi", "channel": "telegram"}'
```

Response:

```json
{"text": "hi", "message_count": 1}
```

## Running tests

```bash
uv run pytest -v
```

## Roadmap

- [ ] **M0** Python foundations, repo, FastAPI skeleton (in progress)
- [ ] **M1** Telegram webhook, echo bot
- [ ] **M2** First LLM call, intent classification
- [ ] **M3** Postgres data model for leads and quotes
- [ ] **M4** Hand-written agent loop with tools (quote lookup, booking)
- [ ] **M5** RAG over business-setup docs
- [ ] **M6** Redis queue, rate limiting, model fallback chain
- [ ] **M7** LangGraph and MCP, approval tiers
- [ ] **M8** Voice notes and Gulf Arabic normalization
- [ ] **M9** Dashboard, tracing, deployment
- [ ] **M10** Arabic benchmark, polish