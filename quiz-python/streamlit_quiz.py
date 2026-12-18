from questions import generate_question
import sys
import streamlit as st
import helper_functions as hf


# Generate the quiz questions
num_questions = int(sys.argv[1])
answers = []

def start_new_quiz():
    questions = generate_question(num_questions)
    st.session_state.quiz_questions = questions

# Initialize Quiz State on First Load
if "quiz_questions" not in st.session_state:
    start_new_quiz()


# Sidebar: Live Score & Restart Button
st.sidebar.title("Quiz Progress")


if st.sidebar.button("Restart Quiz"):
    start_new_quiz()
    st.rerun()


st.title(f"Quiz Time! There are {len(st.session_state.quiz_questions)} questions.")


with st.form("maths_quiz"):
    for i, (question, answer) in enumerate(st.session_state.quiz_questions, start=1):
        user_answer = st.number_input(
            f"Question {i}: {question} = ?",
            value=None,
            step=1
        )

        answers.append(user_answer)

    submitted = st.form_submit_button("Check Answers")



# Calculate the score
if submitted:

    score = 0

    for i in range(len(st.session_state.quiz_questions)):
        correct_answer = st.session_state.quiz_questions[i][1]

        if answers[i] == correct_answer:
            score += 1

    percentage = (score / len(st.session_state.quiz_questions)) * 100

    st.success(f"Your score: {score}/{len(st.session_state.quiz_questions)}")
    st.write(f"Percentage: {percentage:.1f}%")

    if score == len(st.session_state.quiz_questions):
        st.balloons()

st.write("Thanks for playing!")