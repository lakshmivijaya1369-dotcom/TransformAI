from genai.summarizer import generate_summary
from genai.quiz_generator import generate_quiz
from genai.report_generator import generate_report
from genai.qa_generator import generate_qa


def run_agent_workflow(text, output_type):

    if not text or not text.strip():
        raise ValueError("Document content is empty.")

    workflows = {
        "Summary": generate_summary,
        "Quiz": generate_quiz,
        "Report": generate_report,
        "Study Q&A": generate_qa
    }

    generator = workflows.get(output_type)

    if generator is None:
        raise ValueError(f"Unsupported output type: {output_type}")

    result = generator(text)

    if not result:
        raise RuntimeError("AI did not generate any content.")

    return {
        "status": "success",
        "output_type": output_type,
        "result": result
    }