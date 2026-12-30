from fastapi import FastAPI

from backend.api.leads import router as leads_router
from backend.api.scoring import router as scoring_router
from backend.api.ai import router as ai_router

app = FastAPI(
    title="AI B2B Outbound Automation Platform",
    description="AI-powered B2B sales automation platform.",
    version="0.1.0",
)

app.include_router(leads_router)
app.include_router(scoring_router)
app.include_router(ai_router)


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "service": "b2b-outbound-automation-platform",
        "version": "0.1.0",
    }
