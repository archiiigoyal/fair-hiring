from coordinator_agent.agent import CoordinatorAgent

resume_text = """
Computer Science student skilled in Python, Machine Learning,
TensorFlow, SQL. Worked on NLP and Deep Learning projects.
"""

job_description = """
Looking for ML Engineer with Python,
Deep Learning, NLP and SQL experience.
"""

agent = CoordinatorAgent()

result = agent.process_candidate(resume_text, job_description)

print("\n✅ FINAL OUTPUT")
print(result)
