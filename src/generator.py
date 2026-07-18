import google.generativeai as genai

from src.config import GEMINI_API_KEY
from src.database import SportsDatabase
from src.search import SportsWebSearch

genai.configure(api_key=GEMINI_API_KEY)


class QuizGenerator:
    def __init__(self):
        self.db = SportsDatabase()
        self.search = SportsWebSearch()
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def generate_quiz(self, sport, difficulty):
        db_context = self.db.search(sport)
        web_context = self.search.search(sport)

        context = "\n".join(db_context + web_context)

        prompt = f"""
You are a sports quiz generator.

Sport: {sport}
Difficulty: {difficulty}

Context:
{context}

Generate 5 multiple-choice questions.
Each question should have:
- 4 options (A, B, C, D)
- Correct answer
- Short explanation
"""

        response = self.model.generate_content(prompt)
        return response.text