from sqlalchemy import Column, Integer, String, Text, JSON
from app.database import Base

class WikiQuiz(Base):
    __tablename__ = "wiki_quizzes"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, nullable=False)
    title = Column(String)
    summary = Column(Text)
    quiz = Column(JSON)
    related_topics = Column(JSON)
    raw_html = Column(Text)
