from genai.agent_workflow import run_agent_workflow

sample_text = """
Artificial Intelligence is a branch of computer science.

It enables machines to perform tasks that normally require
human intelligence.

Machine learning is a subset of Artificial Intelligence.
It allows computers to learn from data and improve their
performance without being explicitly programmed.

Deep learning is a part of machine learning that uses
neural networks to learn complex patterns.
"""

result = run_agent_workflow(sample_text, "Summary")

print("\n========== TRANSFORMAI AI RESULT ==========")
print("Status:", result["status"])
print("Output Type:", result["output_type"])
print("\nGenerated Summary:")
print(result["result"])
print("===========================================")