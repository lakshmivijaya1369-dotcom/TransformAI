
import json

from genai.model import generate_response
from genai.prompts import quiz_prompt


def generate_quiz(text):

    if not text or not text.strip():
        raise ValueError("Document text cannot be empty.")

    prompt = quiz_prompt(text)

    # Request structured JSON from Ollama.
    response = generate_response(
        prompt,
        response_format="json",
        num_predict=1200
    )

    try:
        quiz_data = json.loads(response)

    except json.JSONDecodeError:
        raise RuntimeError(
            "AI returned invalid quiz data. Please try again."
        )

    questions = quiz_data.get("questions")

    if not isinstance(questions, list) or len(questions) != 5:
        raise RuntimeError(
            "AI must generate exactly 5 quiz questions. Please try again."
        )

    for question in questions:

        if not isinstance(question, dict):
            raise RuntimeError("Invalid question format.")

        options = question.get("options", [])

        if not isinstance(options, list) or len(options) != 4:
            raise RuntimeError(
                "Every question must have exactly 4 options."
            )

        option_ids = [option.get("id") for option in options]

        if option_ids != ["A", "B", "C", "D"]:
            raise RuntimeError(
                "Quiz options must be A, B, C and D."
            )

        if question.get("correct_answer") not in option_ids:
            raise RuntimeError("Correct answer is missing.")

        if not question.get("question") or not question.get("explanation"):
            raise RuntimeError("Question or explanation is missing.")

        if any(not option.get("text") for option in options):
            raise RuntimeError("An option is missing its text.")

    return quiz_data
