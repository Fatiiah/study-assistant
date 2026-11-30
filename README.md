# StudyMate AI 

**Your Personal AI-Powered Learning Assistant**

StudyMate AI is an AI-powered study assistant designed to make learning easier, more organised and more productive. It uses Google's Gemini API to generate personalised learning materials, helping students study smarter and manage their learning goals.

The application combines a simple, interactive frontend with a FastAPI backend to deliver AI-generated educational content.

##  Features

StudyMate AI currently supports six major features:

### 1. Quiz Generator
- Generate multiple-choice questions from any study topic or learning material.
- Customise the number of questions.
- Get correct answers and explanations to support learning.

### 2. Flashcard Generator
- Generate educational flashcards from a topic or study material.
- Receive concise questions and answers for active recall and revision.
- Customise the number of flashcards.

### 3. Topic Summariser
- Turn lengthy study materials into organised summaries.
- Extract main ideas, important concepts and key definitions.
- Make complex topics easier to understand.

### 4. Study Roadmap Generator
- Create personalised study plans based on learning goals.
- Specify a subject and study duration.
- Receive weekly objectives, practical exercises and revision activities.

### 5. Career Roadmap Generator
- Generate career development roadmaps based on a target profession.
- Identify relevant skills, tools and learning resources.
- Explore practical projects, portfolio development and entry-level opportunities.

### 6. AI Resume Reviewer
- Review resumes against a target job role.
- Identify strengths and areas for improvement.
- Receive suggestions for improving professional presentation and tailoring resumes to job applications.

##  Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Backend API development |
| Google Gemini API | AI-powered content generation |
| Pydantic | Request validation and data schemas |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Frontend interactivity and API integration |
| Uvicorn | ASGI server |
| Git & GitHub | Version control |

## API Endpoints

The application exposes the following endpoints:

| Feature | HTTP Method | Endpoint |
|---|---|---|
| Quiz Generator | POST | `/quiz/generate` |
| Flashcard Generator | POST | `/flashcards/generate` |
| Topic Summariser | POST | `/summary/generate` |
| Study Roadmap | POST | `/study-roadmap/generate` |
| Career Roadmap | POST | `/career-roadmap/generate` |
| Resume Reviewer | POST | `/resume/review` |

All endpoints accept JSON requests and return AI-generated content.

## Environment Variables

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | Google Gemini API key |
| `GEMINI_MODEL` | Gemini model used for content generation |

## Future Improvements

Potential improvements planned for future versions include:

- User authentication and personalised accounts.
- Saving and managing generated study materials.
- Downloading summaries and study plans.
- Interactive quizzes with automatic scoring.
- Flashcard review and progress tracking.
- PDF document upload and summarisation.
- A responsive mobile-friendly interface.
- Deployment for public access.

## Project Goals

StudyMate AI was developed to explore the practical application of generative AI in education while building experience in:

- REST API development with FastAPI.
- Integrating third-party AI APIs.
- Backend architecture and modular programming.
- Frontend and backend communication.
- Environment variable management and API security.
- Building practical AI-powered applications.

## Author

**Fatiah Shehu**

Biotechnology Graduate | AI & Machine Learning Enthusiast

GitHub: [@Fatiiah](https://github.com/Fatiiah)

---

*Study smarter. Learn better. Grow further.*

**StudyMate AI** – Making personalised learning more accessible with AI.
