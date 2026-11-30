from fastapi import APIRouter, HTTPException

from app.schemas.flashcards import FlashcardRequest, FlashcardResponse
from app.services.ai_service import generate_flashcards

router = APIRouter(
    prefix="/flashcards",
    tags=["Flashcard Generator"]
)


@router.post("/generate", response_model=FlashcardResponse)
def create_flashcards(request: FlashcardRequest):
    try:
        result = generate_flashcards(
            request.topic,
            request.number_of_cards
        )
        return FlashcardResponse(result=result)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Flashcard generation failed. Please try again."
        )
