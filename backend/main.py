from fastapi import FastAPI
from routes.content import router as content_router
from routes.remediation import router as remediation_router
from routes.chat import router as chat_router

app = FastAPI(title="Adaptive Learning Backend")

@app.get("/health")
def health_check():
    return {"status": "ok"}

app.include_router(content_router, prefix="/api")
app.include_router(remediation_router, prefix="/api")
app.include_router(chat_router, prefix="/api")