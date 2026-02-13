from pydantic import BaseModel


class ChatRequest(BaseModel):
    level: str
    topic: str
    question: str


class ChatResponse(BaseModel):
    response: str