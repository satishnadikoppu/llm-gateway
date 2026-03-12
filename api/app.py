from fastapi import FastAPI, HTTPException
from models.request_models import GenerateRequest
from services.llm_client import generate_response
from services.cache import get_cached_response, set_cached_response
from services.rate_limiter import is_rate_limited
from services.cost_tracker import record_usage, get_usage_stats

app = FastAPI()


@app.post("/generate")
def generate(request: GenerateRequest):

    client_id = "default_client"

    if is_rate_limited(client_id):
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Try again later."
        )

    cache_key = f"{request.model}:{request.prompt}"

    cached = get_cached_response(cache_key)

    if cached:
        return {
            "response": cached,
            "cached": True
        }

    result = generate_response(
        prompt=request.prompt,
        model=request.model
    )

    record_usage(request.model, result["usage"])

    set_cached_response(cache_key, result["text"])

    return {
        "response": result["text"],
        "usage": result["usage"],
        "cached": False
    }


@app.get("/usage")
def usage():

    stats = get_usage_stats()

    return stats
