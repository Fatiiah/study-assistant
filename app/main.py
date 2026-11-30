from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import (
    quiz,
    flashcards,
    summary,
    study_roadmap,
    career_roadmap,
    resume
)

app = FastAPI(
    title="StudyMate AI",
    description="Your personal AI-powered learning assistant",
    version="1.0.0"
)

# Allow requests from your local frontend during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Register routers
app.include_router(quiz.router)
app.include_router(flashcards.router)
app.include_router(summary.router)
app.include_router(study_roadmap.router)
app.include_router(career_roadmap.router)
app.include_router(resume.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to StudyMate AI!",
        "status": "Application is running"
    }
