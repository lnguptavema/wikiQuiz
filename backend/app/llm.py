def generate_quiz(article_text: str):
    # Temporary dummy quiz for testing
    quiz = [
        {
            "question": "Sample question?",
            "options": ["A", "B", "C", "D"],
            "answer": "A",
            "difficulty": "easy",
            "explanation": "Sample explanation."
        }
    ]
    related_topics = ["Sample topic 1", "Sample topic 2"]
    return {"quiz": quiz, "related_topics": related_topics}
