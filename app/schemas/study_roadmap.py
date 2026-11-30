from pydantic import BaseModel, Field


class StudyRoadmapRequest(BaseModel):
    subject: str = Field(min_length=1, max_length=200)
    goal: str = Field(min_length=1, max_length=1000)
    duration_weeks: int = Field(default=4, ge=1, le=52)


class StudyRoadmapResponse(BaseModel):
    result: str
