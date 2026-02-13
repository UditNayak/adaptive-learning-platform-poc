from fastapi import APIRouter
from schemas.remediation import RemediationRequest, RemediationResponse
from services.remediation_service import generate_remediation

router = APIRouter()


@router.post("/remediate", response_model=RemediationResponse)
def remediate(request: RemediationRequest):
    result = generate_remediation(
        request.level,
        request.topic,
        request.selected_answer
    )

    return {"remediation": result}
