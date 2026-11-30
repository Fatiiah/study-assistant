from fastapi import APIRouter, HTTPException

from app.schemas.career_roadmap import (
    CareerRoadmapRequest,
    CareerRoadmapResponse
)
from app.services.ai_service import generate_career_roadmap

router = APIRouter(
    prefix="/career-roadmap",
    tags=["Career Roadmap"]
)


@router.post("/generate", response_model=CareerRoadmapResponse)
def create_career_roadmap(request: CareerRoadmapRequest):
    try:
        result = generate_career_roadmap(
            request.career,
            request.current_level,
            request.interests
        )
        return CareerRoadmapResponse(result=result)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Career roadmap generation failed. Please try again."
        )
