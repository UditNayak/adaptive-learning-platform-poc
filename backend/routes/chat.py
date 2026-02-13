from fastapi import APIRouter
from schemas.chat import ChatRequest, ChatResponse
from services.chat_service import generate_chat_response

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    result = generate_chat_response(
        request.level,
        request.topic,
        request.question
    )

    return {"response": result}