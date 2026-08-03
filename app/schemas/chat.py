from pydantic import BaseModel
from typing import List


class ChatRequest(BaseModel):
    question: str
    k: int = 3


class Source(BaseModel):
    page: int | None = None
    source: str | None = None


class ChatResponse(BaseModel):
    answer: str
    sources: List[Source]