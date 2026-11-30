from google import genai

from app.config import GEMINI_API_KEY, GEMINI_MODEL


def generate_response(prompt: str) -> str:
    """Send a prompt to Gemini and return its response."""

    if not GEMINI_API_KEY:
        raise RuntimeError("Gemini API key is not configured.")

    client = genai.Client(api_key=GEMINI_API_KEY)

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text


# 1. QUIZ GENERATOR

def generate_quiz(topic: str, number_of_questions: int):
    prompt = f"""
    Create {number_of_questions} multiple-choice quiz questions
    based on the following topic:

    {topic}

    Formatting requirements:
    - Put each question under its own heading (### Question 1).
    - Put each answer option on a separate line.
    - Use bullet points for the four options.
    - Leave a blank line between questions.
    - Clearly identify the correct answer.
    - Include a short explanation for each answer.

    Example format:

    ### Question 1

    What is biotechnology?

    - A. The study of stars
    - B. The use of living organisms to develop useful products
    - C. The study of rocks
    - D. The study of planets

    **Correct Answer:** B

    **Explanation:** Biotechnology uses biological systems
    to develop products and processes.

    Make all questions educational and relevant.
    """
    return generate_response(prompt)


# 2. FLASHCARD GENERATOR

def generate_flashcards(topic: str, number_of_cards: int):
    prompt = f"""
    Create {number_of_cards} educational flashcards about:

    {topic}

    Each flashcard should contain:
    - A question or term on the front.
    - A clear and concise answer on the back.

    Number each flashcard.
    """

    return generate_response(prompt)


# 3. TOPIC SUMMARIZER

def summarize_topic(topic: str):
    prompt = f"""
    Create a clear and comprehensive study summary
    of the following material:

    {topic}

    Include:
    - Main ideas
    - Important concepts
    - Key definitions
    - Important points to remember

    Use headings and bullet points.
    Keep the explanation easy to understand.
    """

    return generate_response(prompt)


# 4. STUDY ROADMAP GENERATOR

def generate_study_roadmap(
    subject: str,
    goal: str,
    duration_weeks: int
):
    prompt = f"""
    Create a practical study roadmap.

    Subject: {subject}
    Learning goal: {goal}
    Duration: {duration_weeks} weeks

    Include:
    - Weekly learning objectives
    - Topics to cover
    - Suggested practical exercises
    - Revision activities
    - A final assessment or project

    Arrange the roadmap week by week.
    Make it realistic for a learner.
    """

    return generate_response(prompt)


# 5. CAREER ROADMAP GENERATOR

def generate_career_roadmap(
    career: str,
    current_level: str,
    interests: str
):
    prompt = f"""
    Create a career development roadmap.

    Target career: {career}
    Current experience level: {current_level}
    Interests: {interests}

    Include:
    - Important skills to develop
    - Recommended learning areas
    - Practical projects
    - Tools and technologies to learn
    - Portfolio development
    - Entry-level opportunities
    - Possible long-term career progression

    Arrange the recommendations in clear stages.
    Make the advice practical and realistic.
    """

    return generate_response(prompt)


# 6. RESUME REVIEWER

def review_resume(resume_text: str, target_role: str):
    prompt = f"""
    Review the following resume for the target role:

    Target role: {target_role}

    Resume:
    {resume_text}

    Evaluate:
    - Structure and organisation
    - Clarity and professionalism
    - Relevant skills and experience
    - Achievement descriptions
    - Relevance to the target role

    Provide:
    - Overall feedback
    - Strengths
    - Areas for improvement
    - Specific suggestions for rewriting weak sections
    - Recommendations for tailoring the resume to the role

    Be constructive. Do not invent qualifications or experience.
    """

    return generate_response(prompt)
