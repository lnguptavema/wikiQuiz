from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
import validators
import uvicorn

from . import models, schemas, crud, quiz_generator
from .database import SessionLocal, engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Wiki Quiz Generator API",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Configure CORS - IMPORTANT for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development. In production, specify exact origins
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"]
)

@app.middleware("http")
async def add_cors_headers(request, call_next):
    response = await call_next(request)
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "*"
    return response

@app.post("/api/quizzes/", response_model=schemas.QuizResponse)
async def create_quiz(
    quiz_request: schemas.QuizCreate,
    db: Session = Depends(get_db)
):
    """
    Generate a quiz from Wikipedia URL
    """
    # Validate URL
    if not validators.url(quiz_request.url):
        raise HTTPException(status_code=400, detail="Invalid URL")
    
    if "wikipedia.org" not in quiz_request.url:
        raise HTTPException(status_code=400, detail="Only Wikipedia URLs are supported")
    
    # Check cache
    cached_quiz = crud.get_quiz_by_url(db, quiz_request.url)
    if cached_quiz and not quiz_request.force_refresh:
        return cached_quiz
    
    # Generate new quiz
    try:
        quiz_data = quiz_generator.generate_quiz_from_url(quiz_request.url)
        
        # Store in database
        db_quiz = crud.create_quiz(db, quiz_data)
        return db_quiz
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate quiz: {str(e)}")

@app.get("/api/quizzes/", response_model=List[schemas.QuizList])
async def list_quizzes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List all generated quizzes"""
    quizzes = crud.get_quizzes(db, skip=skip, limit=limit)
    return quizzes

@app.get("/api/quizzes/{quiz_id}", response_model=schemas.QuizResponse)
async def get_quiz(
    quiz_id: int,
    db: Session = Depends(get_db)
):
    """Get quiz by ID"""
    quiz = crud.get_quiz(db, quiz_id)
    if quiz is None:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return quiz

@app.options("/api/quizzes/")
async def options_quizzes():
    """Handle OPTIONS for CORS"""
    return {}

@app.options("/api/quizzes/{quiz_id}")
async def options_quiz_id():
    """Handle OPTIONS for CORS"""
    return {}

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",  # Listen on all interfaces
        port=8000,
        reload=True
    )