from fastapi import APIRouter, HTTPException
from app.schemas.quiz import QuizRequest, QuizResponse
from app.services.ai_service import generate_quiz

router = APIRouter(
    prefix="/quiz",
    tags=["Quiz Generator"]
)


@router.post("/generate", response_model=QuizResponse)
def create_quiz(request: QuizRequest):
    try:
        result = generate_quiz(
            request.topic,
            request.number_of_questions
        )

        return QuizResponse(result=result)

    except Exception as error:
        print(f"QUIZ ERROR: {type(error).__name__}: {error}")

        raise HTTPException(
            status_code=502,
            detail=f"Quiz generation failed: {type(error).__name__}: {error}"
        )
