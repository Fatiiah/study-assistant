from fastapi import APIRouter, HTTPException

from app.schemas.study_roadmap import (
    StudyRoadmapRequest,
    StudyRoadmapResponse
)
from app.services.ai_service import generate_study_roadmap

router = APIRouter(
    prefix="/study-roadmap",
    tags=["Study Roadmap"]
)


@router.post("/generate", response_model=StudyRoadmapResponse)
def create_study_roadmap(request: StudyRoadmapRequest):
    try:
        result = generate_study_roadmap(
            request.subject,
            request.goal,
            request.duration_weeks
        )
        return StudyRoadmapResponse(result=result)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Study roadmap generation failed. Please try again."
        )
