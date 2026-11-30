from pydantic import BaseModel, Field


class QuizRequest(BaseModel):
    topic: str = Field(min_length=1, max_length=15000)
    number_of_questions: int = Field(default=10, ge=1, le=30)


class QuizResponse(BaseModel):
    result: str
