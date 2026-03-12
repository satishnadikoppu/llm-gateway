from pydantic import BaseModel


class GenerateRequest(BaseModel):
    prompt: str
    model: str = "gpt-4o-mini"
