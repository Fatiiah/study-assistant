from fastapi import APIRouter, HTTPException

from app.schemas.summary import SummaryRequest, SummaryResponse
from app.services.ai_service import summarize_topic

router = APIRouter(
    prefix="/summary",
    tags=["Topic Summarizer"]
)


@router.post("/generate", response_model=SummaryResponse)
def create_summary(request: SummaryRequest):
    try:
        result = summarize_topic(request.topic)
        return SummaryResponse(result=result)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Summary generation failed. Please try again."
        )
