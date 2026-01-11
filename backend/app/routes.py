from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal
from .crud import get_quiz_by_url, create_quiz, get_all_quizzes
from .scraper import scrape_wikipedia
from .llm import generate_quiz

router = APIRouter()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Generate Quiz
@router.post("/generate")
def generate_quiz_api(url: str, db: Session = Depends(get_db)):
    existing = get_quiz_by_url(db, url)
    if existing:
        return existing

    scraped = scrape_wikipedia(url)
    llm_output = generate_quiz(scraped["text"])

    data = {
        "url": url,
        "title": scraped["title"],
        "summary": scraped["text"][:300],
        "quiz": llm_output["quiz"],
        "related_topics": llm_output["related_topics"],
        "raw_html": scraped["raw_html"],
    }

    return create_quiz(db, data)

# History
@router.get("/history")
def history(db: Session = Depends(get_db)):
    return get_all_quizzes(db)
