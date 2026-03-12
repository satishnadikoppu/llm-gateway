# LLM Gateway

A FastAPI-based gateway service that acts as a central API layer for LLM requests, providing caching, rate limiting, token usage tracking, and provider routing.

## Architecture

```mermaid
flowchart LR
    A([Client]) --> B[POST /generate]
    B --> C[Rate Limiter]
    C -->|allowed| D[Cache Layer]
    C -->|blocked| E([429 Too Many Requests])
    D -->|cache hit| F([Return Cached Response])
    D -->|cache miss| G[LLM Client Service]
    G --> H([OpenAI API])
    H --> I[Token Usage Tracker]
    I --> J([Response Returned])
```

## API Endpoints

### POST /generate

```json
{
  "prompt": "Explain Kubernetes architecture",
  "model": "gpt-4o-mini"
}
```

Response:

```json
{
  "response": "Kubernetes is...",
  "usage": {
    "prompt_tokens": 12,
    "completion_tokens": 75,
    "total_tokens": 87
  },
  "cached": false
}
```

### GET /usage

Returns aggregated token usage metrics:

```json
{
  "requests": 8,
  "tokens": 1023
}
```

## Features

- LLM request routing
- Response caching (in-memory, cache hit returns instantly)
- Rate limiting (5 requests / 60 seconds per client)
- Token usage tracking
- Provider abstraction (swap OpenAI for any provider)

## Tech Stack

- FastAPI
- Python 3.11
- OpenAI API
- Pydantic
- python-dotenv

## Setup

```bash
git clone https://github.com/yourusername/llm-gateway
cd llm-gateway
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # add your OPENAI_API_KEY
uvicorn api.app:app --reload
```

## Project Structure

```
llm-gateway/
├── api/
│   └── app.py              # FastAPI routes
├── services/
│   ├── llm_client.py       # OpenAI provider wrapper
│   ├── cache.py            # In-memory response cache
│   ├── rate_limiter.py     # Sliding window rate limiter
│   └── cost_tracker.py     # Token usage tracking
├── models/
│   └── request_models.py   # Pydantic request schema
├── db/
│   └── schema.sql          # Schema for persistent storage (future)
├── requirements.txt
└── .env.example
```
