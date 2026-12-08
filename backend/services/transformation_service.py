
from starlette.concurrency import run_in_threadpool

from genai.agent_workflow import run_agent_workflow


async def transform_content(text: str, output_type: str):

    supported_types = [
        "Summary",
        "Quiz",
        "Report",
        "Study Q&A"
    ]

    if output_type not in supported_types:
        raise ValueError("Unsupported transformation type.")

    if not text or not text.strip():
        raise ValueError("Source content cannot be empty.")

    # Run the GenAI workflow without blocking FastAPI.
    result = await run_in_threadpool(
        run_agent_workflow,
        text,
        output_type
    )

    return result
