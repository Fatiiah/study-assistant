from pydantic import BaseModel, Field


class CareerRoadmapRequest(BaseModel):
    career: str = Field(min_length=1, max_length=200)
    current_level: str = Field(min_length=1, max_length=100)
    interests: str = Field(min_length=1, max_length=2000)


class CareerRoadmapResponse(BaseModel):
    result: str
