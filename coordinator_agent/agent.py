from skill_agent.agent import SkillAgent
from bias_agent.agent import BiasAgent
from matching_agent.agent import MatchingAgent

class CoordinatorAgent:
    def __init__(self):
        self.skill_agent = SkillAgent()
        self.bias_agent = BiasAgent()
        self.matching_agent = MatchingAgent()

    def process_candidate(self, resume_text, job_description):

        print("🔍 Extracting skills...")
        skills = self.skill_agent.extract_skills(resume_text)

        print("⚖️ Checking bias...")
        bias = self.bias_agent.check_bias(resume_text)

        print("🎯 Matching candidate...")
        match_result = self.matching_agent.match_candidate(
            skills, job_description
        )

        return {
            "skills": skills,
            "bias_risk": bias,
            "match_result": match_result
        }
