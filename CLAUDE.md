# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Run the API server
python main.py

# Run with Docker Compose (MongoDB included)
docker compose up

# Install dependencies
pip install -r requirements.txt
```

The server starts on the port defined by `PORT` in `.env` (defaults to `8000`).

## Environment Variables

Copy `.env.example` if available, or create `.env` at the project root with:

```
PORT=8000
MONGO_URL=mongodb://admin:admin@localhost:27017/chatdb?authSource=admin
MONGO_DATABASE=chatdb
OPENAI_API_KEY=sk-...
```

`config/env.py` uses `pydantic-settings` and validates these at startup — missing or empty values raise immediately.

## Architecture

**Entry point**: `main.py` — FastAPI app with a `lifespan` context manager that connects/disconnects MongoDB on startup/shutdown.

**Layer structure**:
- `config/` — cross-cutting concerns: env vars (`env.py`), DB clients (`db.py`), logging (`loggin.py`)
- `app/api/v1/` — versioned routers; currently `message_router.py` exposes `POST /chat` and `GET /index`
- `app/api/controller/` — business logic layer (currently empty stubs)
- `models/` — plain Python dataclasses; `Message` handles serialization to/from dicts and MongoDB documents

**DB clients** (`config/db.py`): async Motor client for MongoDB and `redis.asyncio` for Redis. Both are module-level globals initialized in `lifespan`. Use `get_mongo_client()` / `get_redis_client()` to access them from routers or controllers.

**Logging**: `config/loggin.py` sets up a root logger with a `RotatingFileHandler` (5 MB, 3 backups) writing to `logs/api.log` and a stdout handler for Cloud Run compatibility. Call `setup_logging()` once at import time (already done in `main.py`).

## Key Dependencies

| Package | Purpose |
|---------|---------|
| `fastapi` | Web framework |
| `motor` | Async MongoDB driver |
| `redis` | Async Redis client |
| `openai` | OpenAI API client |
| `pydantic-settings` | Typed env var loading |
| `uvicorn` | ASGI server |
