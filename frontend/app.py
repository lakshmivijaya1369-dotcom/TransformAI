import json
from datetime import datetime
from pathlib import Path

import requests
import streamlit as st


# ==========================================
# CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TransformAI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Backend API configuration
import os

API_URL = os.getenv("API_URL", "").strip()

if not API_URL:
    try:
        API_URL = st.secrets["API_URL"]
    except Exception:
        API_URL = "http://127.0.0.1:8000"

API_URL = API_URL.rstrip("/")


# ==========================================
# LOAD CSS
# ==========================================

CSS_PATH = Path(__file__).parent / "style.css"

if CSS_PATH.exists():
    with open(CSS_PATH, "r", encoding="utf-8") as css_file:
        st.markdown(
            f"<style>{css_file.read()}</style>",
            unsafe_allow_html=True,
        )


# ==========================================
# SESSION STATE
# ==========================================

if "documents" not in st.session_state:
    st.session_state.documents = []

if "generated_result" not in st.session_state:
    st.session_state.generated_result = None

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

# A new attempt number gives each quiz's radio widgets fresh keys.
if "quiz_attempt" not in st.session_state:
    st.session_state.quiz_attempt = 0

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def make_download_text(value):
    """Convert AI output (text, dict, or list) into downloadable text."""
    if isinstance(value, (dict, list)):
        return json.dumps(value, indent=4, ensure_ascii=False)
    return str(value)


def go_to_transform():
    st.session_state.page = "Transform Content"


def display_quiz(quiz_data):
    """Render a five-question quiz and show feedback after submission."""

    questions = quiz_data.get("questions", [])

    if not isinstance(questions, list) or len(questions) != 5:
        st.error("The generated quiz does not contain exactly five questions.")
        return

    attempt = st.session_state.quiz_attempt
    form_key = f"interactive_quiz_form_{attempt}"

    st.markdown(
        "Answer all five questions. Your correct answers will be shown "
        "only after you submit the quiz."
    )

    # ------------------------------------------
    # QUIZ QUESTIONS - BEFORE SUBMISSION
    # ------------------------------------------

    if not st.session_state.quiz_submitted:

        with st.form(key=form_key):

            for index, question in enumerate(questions):
                st.markdown(f"#### Question {index + 1}")
                st.write(question.get("question", "Question unavailable."))

                options = question.get("options", [])
                option_text = {
                    option["id"]: option["text"]
                    for option in options
                }

                st.radio(
                    f"Choose your answer for Question {index + 1}",
                    options=["A", "B", "C", "D"],
                    format_func=lambda option, choices=option_text: (
                        f"{option}) {choices.get(option, 'Option unavailable')}"
                    ),
                    index=None,
                    key=f"quiz_answer_{attempt}_{index}",
                )

                st.markdown("---")

            submitted = st.form_submit_button(
                "Submit Quiz",
                use_container_width=True,
            )

        if submitted:
            answers = [
                st.session_state.get(f"quiz_answer_{attempt}_{index}")
                for index in range(5)
            ]

            if any(answer is None for answer in answers):
                st.warning("Please answer all five questions before submitting.")
            else:
                st.session_state.quiz_submitted = True
                st.rerun()

    # ------------------------------------------
    # RESULTS - AFTER SUBMISSION
    # ------------------------------------------

    if st.session_state.quiz_submitted:

        score = 0

        for index, question in enumerate(questions):
            selected = st.session_state.get(
                f"quiz_answer_{attempt}_{index}"
            )
            if selected == question.get("correct_answer"):
                score += 1

        total = len(questions)
        percentage = (score / total) * 100

        st.markdown("## 🏆 Your Quiz Results")

        score_col, percentage_col = st.columns(2)

        with score_col:
            st.metric("Your Score", f"{score}/{total}")

        with percentage_col:
            st.metric("Percentage", f"{percentage:.0f}%")

        st.progress(percentage / 100)

        if score == total:
            st.success("Excellent! You answered every question correctly.")
        elif score >= 3:
            st.success("Good work! Review the explanations to improve further.")
        else:
            st.info("Keep practising. Review the correct answers below.")

        st.markdown("### Answer Review")

        for index, question in enumerate(questions):
            selected = st.session_state.get(
                f"quiz_answer_{attempt}_{index}"
            )
            correct = question.get("correct_answer")

            options = question.get("options", [])
            option_lookup = {
                option["id"]: option["text"]
                for option in options
            }

            selected_text = option_lookup.get(selected, "Unknown answer")
            correct_text = option_lookup.get(correct, "Unknown answer")

            st.markdown(
                f"#### Question {index + 1}: "
                f"{question.get('question', '')}"
            )

            if selected == correct:
                st.success(f"Correct! Your answer: {selected}) {selected_text}")
            else:
                st.error(f"Incorrect. Your answer: {selected}) {selected_text}")
                st.info(f"Correct answer: {correct}) {correct_text}")

            st.write(
                f"**Explanation:** "
                f"{question.get('explanation', 'No explanation provided.')}"
            )
            st.markdown("---")

        if st.button("Retake Quiz", use_container_width=True):
            # A fresh attempt number creates new widget keys without
            # trying to delete Streamlit widget state after rendering.
            st.session_state.quiz_attempt += 1
            st.session_state.quiz_submitted = False
            st.rerun()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.markdown("# ✨ TransformAI")
    st.caption("AI Content Transformation Platform")
    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Transform Content", "My Documents", "About Project"],
        key="page",
    )

    st.markdown("---")
    st.markdown("### AI STATUS")

    try:
        health_response = requests.get(
            f"{API_URL}/api/health",
            timeout=5,
        )

        if health_response.status_code == 200:
            st.success("Backend Connected")
        else:
            st.warning("Backend Issue")

    except requests.exceptions.RequestException:
        st.error("Backend Offline")

    st.markdown("---")
    st.caption("CDS208 Final Project")


# ==========================================
# HEADER
# ==========================================

st.markdown(
    """
    <div class="main-header">
        <div>
            <p class="small-heading">WELCOME TO TRANSFORMAI</p>
            <h1>Transform your content with <span>AI.</span></h1>
            <p class="subtitle">
                Upload documents and turn them into useful learning materials.
            </p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown("## Your AI Workspace")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="stat-card">
                <p>CONTENT TYPES</p>
                <h2>04</h2>
                <span>Available transformations</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="stat-card">
                <p>SUPPORTED FILES</p>
                <h2>PDF / TXT</h2>
                <span>Document formats</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="stat-card">
                <p>DOCUMENTS PROCESSED</p>
                <h2>{len(st.session_state.documents)}</h2>
                <span>Current session</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("## What would you like to create?")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class="feature-card">
                <h3>📄 Smart Summaries</h3>
                <p>Convert lengthy documents into simple summaries.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="feature-card">
                <h3>📝 AI Quizzes</h3>
                <p>Generate multiple-choice questions from documents.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="feature-card">
                <h3>📊 Structured Reports</h3>
                <p>Create organized reports from your content.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="feature-card">
                <h3>💡 Study Q&A</h3>
                <p>Create useful study questions and answers.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")

    st.button(
        "Start Transforming",
        use_container_width=True,
        on_click=go_to_transform,
    )


# ==========================================
# TRANSFORM CONTENT
# ==========================================

elif page == "Transform Content":

    st.markdown("## Transform Your Document")
    st.write(
        "Upload a PDF or TXT document and select the AI output you need."
    )

    uploaded_file = st.file_uploader(
        "Upload your document",
        type=["pdf", "txt"],
        help="Supported formats: PDF and TXT",
    )

    output_type = st.selectbox(
        "Choose transformation type",
        ["Summary", "Quiz", "Report", "Study Q&A"],
    )

    if uploaded_file:
        st.success(f"Selected file: {uploaded_file.name}")

    generate = st.button(
        "✨ Transform with AI",
        disabled=uploaded_file is None,
        use_container_width=True,
    )

    if generate:

        try:
            with st.spinner("Uploading and extracting document text..."):

                upload_response = requests.post(
                    f"{API_URL}/api/upload",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type or "application/octet-stream",
                        )
                    },
                    timeout=120,
                )

                upload_response.raise_for_status()
                upload_data = upload_response.json()
                extracted_text = upload_data.get("extracted_text", "")

            if not extracted_text or not extracted_text.strip():
                st.error("No readable text was found in this document.")

            else:
                with st.spinner(
                    f"Generating your {output_type} using AI..."
                ):
                    transform_response = requests.post(
                        f"{API_URL}/api/transform",
                        json={
                            "text": extracted_text,
                            "output_type": output_type,
                        },
                        timeout=300,
                    )

                    transform_response.raise_for_status()
                    result_data = transform_response.json()

                generated_result = {
                    "filename": uploaded_file.name,
                    "output_type": output_type,
                    "result": result_data["result"],
                    "character_count": len(extracted_text),
                    "created_at": datetime.now().strftime(
                        "%d-%m-%Y %I:%M %p"
                    ),
                }

                st.session_state.generated_result = generated_result
                st.session_state.documents.append(generated_result.copy())

                # Start a clean quiz attempt whenever a new Quiz is generated.
                if output_type == "Quiz":
                    st.session_state.quiz_attempt += 1
                    st.session_state.quiz_submitted = False

                st.success("Your document was transformed successfully!")

        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to FastAPI. "
                "Please start your backend server on port 8000."
            )

        except requests.exceptions.Timeout:
            st.error(
                "The request timed out. Try again or use a smaller document."
            )

        except requests.exceptions.HTTPError as error:
            st.error(f"Backend returned an error: {error}")

            if error.response is not None:
                st.code(error.response.text)

        except (KeyError, ValueError) as error:
            st.error(f"The backend returned an unexpected response: {error}")

        except requests.exceptions.RequestException as error:
            st.error(f"Request failed: {error}")

        except Exception as error:
            st.error(f"Something went wrong: {error}")

    # ==========================================
    # DISPLAY GENERATED RESULT
    # ==========================================

    if st.session_state.generated_result:

        result = st.session_state.generated_result
        ai_result = result["result"]

        st.markdown("---")
        st.markdown("## ✨ Generated AI Result")

        st.markdown(f"**Document:** {result['filename']}")
        st.markdown(f"**Output type:** {result['output_type']}")
        st.caption(
            f"Extracted characters: {result['character_count']}"
        )

        # Interactive quiz instead of displaying a raw Python dictionary.
        if result["output_type"] == "Quiz" and isinstance(ai_result, dict):
            display_quiz(ai_result)

        else:
            st.markdown("### AI Output")

            if isinstance(ai_result, (dict, list)):
                st.json(ai_result)
            else:
                st.markdown(str(ai_result))

        # All output types can be downloaded as a text file.
        download_content = make_download_text(ai_result)

        st.download_button(
            label="⬇️ Download Result as TXT",
            data=download_content,
            file_name="TransformAI_Result.txt",
            mime="text/plain",
            use_container_width=True,
        )


# ==========================================
# MY DOCUMENTS
# ==========================================

elif page == "My Documents":

    st.markdown("## My Documents")

    documents = st.session_state.documents

    if not documents:
        st.info(
            "No documents processed yet. "
            "Go to Transform Content to get started."
        )

    else:
        for index, document in enumerate(reversed(documents)):

            with st.expander(
                f"{document['filename']} — {document['output_type']}"
            ):

                st.caption(f"Created: {document['created_at']}")

                document_result = document["result"]

                if isinstance(document_result, (dict, list)):
                    st.json(document_result)
                else:
                    st.markdown(str(document_result))

                st.download_button(
                    "Download Result",
                    data=make_download_text(document_result),
                    file_name=f"TransformAI_Result_{index + 1}.txt",
                    mime="text/plain",
                    key=f"download_document_{index}",
                )


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.markdown("## About TransformAI")

    st.write(
        """
        TransformAI is a Generative AI platform that automatically
        converts documents into useful educational content.
        """
    )

    st.markdown("### Technologies Used")

    technologies = [
        "Python",
        "Streamlit",
        "FastAPI",
        "Ollama",
        "Llama 3.2",
        "Prompt Engineering",
        "Agentic AI Workflows",
        "PDF and TXT Processing",
    ]

    for technology in technologies:
        st.markdown(f"- {technology}")

    st.markdown("### Available Transformations")

    st.markdown(
        """
        - Summary generation
        - Multiple-choice quiz generation
        - Structured report generation
        - Study questions and answers
        """
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div class="footer">
        TransformAI | CDS208 Final Project
        <br>
        Powered by Generative AI
    </div>
    """,
    unsafe_allow_html=True,
)
