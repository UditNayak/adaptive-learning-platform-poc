from fastapi import APIRouter
from schemas.content import ContentRequest, ContentResponse
from services.content_service import generate_content

router = APIRouter()


@router.post("/content", response_model=ContentResponse)
def create_content(request: ContentRequest):
    return generate_content(request.level, request.topic)