from pydantic import BaseModel


class RemediationRequest(BaseModel):
    level: str
    topic: str
    selected_answer: str


class RemediationResponse(BaseModel):
    remediation: str