import streamlit as st
from google import genai
import json
import os
from dotenv import load_dotenv

load_dotenv()

# --------------------------------------------------
# Gemini setup
# --------------------------------------------------

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("GEMINI_API_KEY is not set.")
    st.stop()

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.6-flash"

HISTORY_FILE = "study_history.json"


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Study Buddy",
    page_icon="📚",
    layout="centered"
)


# --------------------------------------------------
# Load saved history
# --------------------------------------------------

def load_history():

    if os.path.exists(HISTORY_FILE):

        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                return json.load(file)

        except Exception:
            return []

    return []


def save_history(history):

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


# --------------------------------------------------
# Session state
# --------------------------------------------------

if "stage" not in st.session_state:
    st.session_state.stage = "topic_input"

if "topic" not in st.session_state:
    st.session_state.topic = ""

if "overview" not in st.session_state:
    st.session_state.overview = ""

if "quiz" not in st.session_state:
    st.session_state.quiz = []

if "user_answers" not in st.session_state:
    st.session_state.user_answers = []

if "score" not in st.session_state:
    st.session_state.score = 0

if "history" not in st.session_state:
    st.session_state.history = load_history()


# --------------------------------------------------
# Functions
# --------------------------------------------------

def reset_current_chat():

    st.session_state.stage = "topic_input"
    st.session_state.topic = ""
    st.session_state.overview = ""
    st.session_state.quiz = []
    st.session_state.user_answers = []
    st.session_state.score = 0


def load_topic(index):

    selected = st.session_state.history[index]

    st.session_state.topic = selected["topic"]
    st.session_state.overview = selected["overview"]
    st.session_state.quiz = selected["quiz"]
    st.session_state.user_answers = []
    st.session_state.score = 0
    st.session_state.stage = "quiz_active"


def generate_study_material(topic):

    prompt = f"""
You are an educational study assistant.

Topic: {topic}

Generate:

1. A concept overview in exactly 2 paragraphs.
2. A multiple-choice quiz containing exactly 3 questions.

Each question must have exactly 4 options.

Return ONLY valid JSON.
Do not use markdown.
Do not use ```json.

Use exactly this structure:

{{
    "overview": "Two paragraph concept overview here.",
    "quiz": [
        {{
            "question": "Question 1",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ],
            "answer": "Option A",
            "explanation": "Detailed explanation."
        }},
        {{
            "question": "Question 2",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ],
            "answer": "Option B",
            "explanation": "Detailed explanation."
        }},
        {{
            "question": "Question 3",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ],
            "answer": "Option C",
            "explanation": "Detailed explanation."
        }}
    ]
}}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)


# --------------------------------------------------
# LEFT SIDEBAR - CHATGPT STYLE HISTORY
# --------------------------------------------------

st.sidebar.title("📚 Study Buddy")

# New Chat button
if st.sidebar.button(
    "➕ New Chat",
    use_container_width=True
):

    reset_current_chat()
    st.rerun()


st.sidebar.divider()

st.sidebar.subheader("🕘 Study History")


# Display previous topics
if len(st.session_state.history) == 0:

    st.sidebar.caption("No study topics yet.")

else:

    for i, item in enumerate(st.session_state.history):

        topic_name = item["topic"]

        # Limit long topic names
        if len(topic_name) > 30:
            topic_name = topic_name[:30] + "..."

        if st.sidebar.button(
            f"📖 {topic_name}",
            key=f"history_{i}",
            use_container_width=True
        ):

            load_topic(i)
            st.rerun()


# --------------------------------------------------
# Reset History
# --------------------------------------------------

st.sidebar.divider()

if st.sidebar.button(
    "🗑️ Clear History",
    use_container_width=True
):

    st.session_state.history = []

    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)

    reset_current_chat()

    st.rerun()


# --------------------------------------------------
# STAGE 1: Topic Input
# --------------------------------------------------

if st.session_state.stage == "topic_input":

    st.title("📚 Multi-Step Interactive Study Buddy")

    st.write(
        "Enter a topic and Gemini will create "
        "study notes and a 3-question quiz."
    )

    topic = st.text_input(
        "Enter a topic:",
        placeholder="Example: TCP vs UDP"
    )

    if st.button(
        "🚀 Generate Study Material",
        use_container_width=True
    ):

        if not topic.strip():

            st.warning("Please enter a topic.")

        else:

            with st.spinner(
                "Generating study material..."
            ):

                try:

                    result = generate_study_material(topic)

                    # Save current topic
                    st.session_state.topic = topic
                    st.session_state.overview = result["overview"]
                    st.session_state.quiz = result["quiz"]

                    st.session_state.user_answers = []
                    st.session_state.score = 0

                    # --------------------------------------------------
                    # SAVE TO HISTORY
                    # --------------------------------------------------

                    new_chat = {
                        "topic": topic,
                        "overview": result["overview"],
                        "quiz": result["quiz"]
                    }

                    # If same topic already exists,
                    # remove the old copy
                    st.session_state.history = [
                        item
                        for item in st.session_state.history
                        if item["topic"].lower() != topic.lower()
                    ]

                    # Add newest topic at the beginning
                    st.session_state.history.insert(
                        0,
                        new_chat
                    )

                    save_history(
                        st.session_state.history
                    )

                    # Move to quiz
                    st.session_state.stage = "quiz_active"

                    st.rerun()

                except Exception as e:

                    st.error(
                        "Something went wrong while generating the study material."
                    )

                    st.code(str(e))


# --------------------------------------------------
# STAGE 2: Interactive Quiz
# --------------------------------------------------

elif st.session_state.stage == "quiz_active":

    st.title("📖 Study Notes")

    st.subheader(
        st.session_state.topic
    )

    st.write(
        st.session_state.overview
    )

    st.divider()

    st.title("📝 Quiz")

    st.write(
        "Answer all 3 questions and submit your answers."
    )

    with st.form("quiz_form"):

        selected_answers = []

        for i, question in enumerate(
            st.session_state.quiz
        ):

            st.subheader(
                f"Question {i + 1}"
            )

            answer = st.radio(
                question["question"],
                question["options"],
                key=f"question_{i}"
            )

            selected_answers.append(answer)

        submitted = st.form_submit_button(
            "✅ Submit Quiz",
            use_container_width=True
        )

        if submitted:

            st.session_state.user_answers = selected_answers

            st.session_state.stage = "graded"

            st.rerun()


# --------------------------------------------------
# STAGE 3: Grading
# --------------------------------------------------

elif st.session_state.stage == "graded":

    st.title("🎯 Quiz Results")

    score = 0

    for i, question in enumerate(
        st.session_state.quiz
    ):

        correct_answer = question["answer"]

        user_answer = st.session_state.user_answers[i]

        st.subheader(
            f"Question {i + 1}"
        )

        st.write(
            question["question"]
        )

        if user_answer == correct_answer:

            score += 1

            st.success(
                f"✅ Correct: {user_answer}"
            )

        else:

            st.error(
                f"❌ Your answer: {user_answer}"
            )

            st.info(
                f"Correct answer: {correct_answer}"
            )

        st.write(
            f"💡 **Explanation:** "
            f"{question['explanation']}"
        )

        st.divider()

    st.session_state.score = score

    st.metric(
        label="Final Score",
        value=f"{score}/3"
    )

    if score == 3:

        st.success(
            "🏆 Excellent! You got all 3 questions correct!"
        )

    elif score >= 2:

        st.warning(
            "👍 Good job! Review the questions you missed."
        )

    else:

        st.info(
            "📖 Keep studying and try again!"
        )

    if st.button(
        "🔄 Study Another Topic",
        use_container_width=True
    ):

        reset_current_chat()

        st.rerun()