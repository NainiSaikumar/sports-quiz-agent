import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

CHROMA_DB_PATH = "chroma_db"
COLLECTION_NAME = "sports_quiz"

SPORTS = [
    "Cricket",
    "Football",
    "Basketball",
    "Badminton",
    "Tennis"
]

DIFFICULTY_LEVELS = [
    "Easy",
    "Medium",
    "Hard"
]