from pydantic import BaseModel, Field


class ResumeRequest(BaseModel):
    resume_text: str = Field(min_length=1, max_length=20000)
    target_role: str = Field(min_length=1, max_length=200)


class ResumeResponse(BaseModel):
    result: str
