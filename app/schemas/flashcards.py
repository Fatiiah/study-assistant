from pydantic import BaseModel, Field


class FlashcardRequest(BaseModel):
    topic: str = Field(min_length=1, max_length=15000)
    number_of_cards: int = Field(default=10, ge=1, le=50)


class FlashcardResponse(BaseModel):
    result: str
