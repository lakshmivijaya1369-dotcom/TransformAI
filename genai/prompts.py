
def summary_prompt(text):

    return f"""
You are an expert educational assistant.

TASK:
Create a clear and informative summary of the
following source content.

INSTRUCTIONS:
1. Identify the main topic.
2. Extract important concepts.
3. Explain key points in simple English.
4. Use headings and bullet points.
5. Preserve important facts and terminology.
6. Do not invent information.
7. Include a short conclusion.

SOURCE CONTENT:
{text}

GENERATE THE SUMMARY:
"""



def quiz_prompt(text):

    return f"""
You are an expert examination question creator.

TASK:
Create exactly 5 multiple-choice questions using ONLY the source content.

STRICT RULES:
1. Generate exactly 5 different questions.
2. Each question must have exactly 4 options.
3. Every question must have exactly one correct answer.
4. Use option IDs A, B, C and D.
5. Include a short explanation for the correct answer.
6. Do not reveal the answer inside the question.
7. Do not invent facts or use outside knowledge.
8. If the source does not contain enough information, create fewer
   unsupported details rather than inventing facts. However, aim for
   exactly 5 questions from the available content.
9. Return valid JSON only.
10. Do not include Markdown code fences or introductory text.

REQUIRED JSON FORMAT:
{{
  "questions": [
    {{
      "question": "Write the question here",
      "options": [
        {{"id": "A", "text": "First option"}},
        {{"id": "B", "text": "Second option"}},
        {{"id": "C", "text": "Third option"}},
        {{"id": "D", "text": "Fourth option"}}
      ],
      "correct_answer": "B",
      "explanation": "Explain why B is correct using the source."
    }}
  ]
}}

SOURCE CONTENT:
{text}

RETURN THE JSON QUIZ:
"""



def report_prompt(text):

    return f"""
You are a professional report writer.

TASK:
Generate a structured report using the source content.

REPORT FORMAT:
1. Title
2. Introduction
3. Objectives
4. Main Discussion
5. Important Findings
6. Conclusion

INSTRUCTIONS:
- Use clear headings.
- Explain important concepts.
- Maintain professional language.
- Do not invent facts.
- Use only the provided source content.

SOURCE CONTENT:
{text}

GENERATE THE REPORT:
"""


def qa_prompt(text):

    return f"""
You are an educational question-answer assistant.

TASK:
Create 5 useful study questions and answers.

INSTRUCTIONS:
1. Generate exactly 5 questions.
2. Give a clear answer for each question.
3. Cover important concepts.
4. Use simple English.
5. Answers must be based on the source content.
6. Do not invent information.

SOURCE CONTENT:
{text}

GENERATE STUDY QUESTIONS AND ANSWERS:
"""
