
from genai.model import generate_response
from genai.prompts import qa_prompt


def generate_qa(text):

    if not text.strip():
        raise ValueError("Document text cannot be empty.")

    prompt = qa_prompt(text)

    return generate_response(prompt)
