
from genai.model import generate_response
from genai.prompts import summary_prompt


def generate_summary(text):

    if not text.strip():
        raise ValueError("Document text cannot be empty.")

    prompt = summary_prompt(text)

    result = generate_response(prompt)

    return result
