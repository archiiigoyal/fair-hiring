from common.config import get_llm

class MatchingAgent:
    def __init__(self):
        self.llm = get_llm()

    def match_candidate(self, skills, job_description):
        prompt = f"""
        Candidate Skills:
        {skills}

        Job Description:
        {job_description}

        Give:
        1. Match Score (0-100)
        2. Short reasoning (2 lines max)
        """
        response = self.llm.invoke(prompt)
        return response.content
