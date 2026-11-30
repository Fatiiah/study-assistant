from pydantic import BaseModel, Field


class SummaryRequest(BaseModel):
    topic: str = Field(min_length=1, max_length=20000)


class SummaryResponse(BaseModel):
    result: str
