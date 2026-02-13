from common.config import get_llm

class SkillAgent:
    def __init__(self):
        self.llm = get_llm()

    def extract_skills(self, resume_text):
        prompt = f"""
        Extract technical and soft skills from this resume:
        {resume_text}

        Return as comma separated list only.
        """
        response = self.llm.invoke(prompt)
        return response.content
