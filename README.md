# 🏆 AI-Powered Sports Quiz Generator

An AI-powered web application that generates sports quizzes using **Retrieval-Augmented Generation (RAG)**. The application combines a local knowledge base (ChromaDB), real-time web search (DuckDuckGo), and Google's Gemini AI to generate accurate and engaging multiple-choice quizzes.

---

## 📌 Features

- 🏏 Select a sport (Cricket, Football, Tennis, Basketball, Badminton)
- 🎯 Choose quiz difficulty (Easy, Medium, Hard)
- 🤖 AI-generated multiple-choice questions
- 🔄 Regenerate quizzes instantly
- 📚 Retrieval-Augmented Generation (RAG)
- 🗂️ ChromaDB vector database for local knowledge retrieval
- 🌐 DuckDuckGo Search for the latest sports information
- ⚡ Google Gemini AI for intelligent quiz generation
- 🎨 User-friendly Streamlit interface

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- ChromaDB
- Sentence Transformers
- DuckDuckGo Search
- python-dotenv

---

## 📂 Project Structure

```
sports-quiz-agent/
│
├── app.py
├── README.md
├── requirements.txt
├── .env
│
├── data/
│   └── sports_facts.json
│
├── chroma_db/
│
├── src/
│   ├── config.py
│   ├── database.py
│   ├── search.py
│   └── generator.py
│
└── venv/
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/sports-quiz-agent.git
cd sports-quiz-agent
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure API Key

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

You can get a free API key from:

https://aistudio.google.com/

---

## ▶️ Run the Application

```bash
python -m streamlit run app.py
```

Open:

```
http://localhost:8501
```

---

## 🚀 How It Works

1. User selects a sport.
2. User selects difficulty.
3. ChromaDB retrieves relevant sports information.
4. DuckDuckGo fetches recent sports information.
5. Both sources are combined using the RAG approach.
6. Gemini AI generates 5 multiple-choice quiz questions.
7. The quiz is displayed in the Streamlit interface.

---

## 📸 Output

- Select Sport
- Select Difficulty
- Click **Generate Quiz**
- View AI-generated MCQs
- Click **Regenerate Quiz** for a new set of questions

---

## 📌 Future Enhancements

- User login
- Quiz score calculation
- Timer
- Leaderboard
- PDF export
- More sports
- Image-based questions

---

## 👨‍💻 Author

**Naini Saikumar**

MCA Student

---

## 📄 License

This project is developed for educational and assignment purposes.