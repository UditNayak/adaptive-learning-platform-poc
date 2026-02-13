from pydantic import BaseModel
from typing import List, Dict


class ContentRequest(BaseModel):
    level: str
    topic: str


class Quiz(BaseModel):
    question: str
    options: List[str]
    correct_answer: str
    hint: str


class ContentResponse(BaseModel):
    explanation: str
    resources: Dict
    quiz: Quiz