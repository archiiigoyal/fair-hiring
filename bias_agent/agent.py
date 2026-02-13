from common.config import get_llm

class BiasAgent:
    def __init__(self):
        self.llm = get_llm()

    def check_bias(self, resume_text):
        prompt = f"""
        Analyze this resume for potential bias indicators 
        (gender, caste, college prestige bias, location bias).

        Return only: LOW, MEDIUM, or HIGH.

        Resume:
        {resume_text}
        """
        response = self.llm.invoke(prompt)
        return response.content
