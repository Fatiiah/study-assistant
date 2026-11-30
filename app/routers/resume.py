from fastapi import APIRouter, HTTPException

from app.schemas.resume import ResumeRequest, ResumeResponse
from app.services.ai_service import review_resume

router = APIRouter(
    prefix="/resume",
    tags=["Resume Reviewer"]
)


@router.post("/review", response_model=ResumeResponse)
def create_resume_review(request: ResumeRequest):
    try:
        result = review_resume(
            request.resume_text,
            request.target_role
        )
        return ResumeResponse(result=result)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Resume review failed. Please try again."
        )
