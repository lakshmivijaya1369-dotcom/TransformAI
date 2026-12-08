
from genai.model import generate_response
from genai.prompts import report_prompt


def generate_report(text):

    if not text.strip():
        raise ValueError("Document text cannot be empty.")

    prompt = report_prompt(text)

    return generate_response(prompt)
