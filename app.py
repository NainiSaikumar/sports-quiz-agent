import streamlit as st
from src.generator import QuizGenerator

st.set_page_config(page_title="AI Sports Quiz Generator", page_icon="🏆")

st.title("🏆 AI-Powered Sports Quiz Generator")

sport = st.selectbox(
    "Select Sport",
    ["Cricket", "Football", "Badminton", "Tennis", "Basketball"]
)

difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

if "generator" not in st.session_state:
    st.session_state.generator = QuizGenerator()

if st.button("🎯 Generate Quiz"):
    with st.spinner("Generating quiz..."):
        quiz = st.session_state.generator.generate_quiz(sport, difficulty)
    st.markdown(quiz)

if st.button("🔄 Regenerate Quiz"):
    with st.spinner("Generating new quiz..."):
        quiz = st.session_state.generator.generate_quiz(sport, difficulty)
    st.markdown(quiz)