from .base_agent import BaseAgent
from typing import Dict, Any


class JobMatchingAgent(BaseAgent):
    def __init__(self):
        super().__init__("岗位匹配Agent")

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.log("开始岗位匹配分析...")
        
        parsed_resume = input_data.get("parsed_resume", {})
        job_requirements = input_data.get("job_requirements", {})
        
        match_score = self._calculate_match_score(parsed_resume, job_requirements)
        match_reasons = self._generate_match_reasons(parsed_resume, job_requirements)
        
        self.log(f"匹配完成，得分: {match_score}")
        return {
            "agent": self.name,
            "status": "success",
            "data": {
                "match_score": match_score,
                "match_reasons": match_reasons,
                "match_level": self._get_match_level(match_score)
            }
        }

    def _calculate_match_score(self, resume: Dict, job: Dict) -> int:
        score = 0
        
        resume_skills = set(resume.get("skills", []))
        job_skills = set(job.get("required_skills", []))
        skill_overlap = len(resume_skills & job_skills)
        skill_total = len(job_skills) if job_skills else 1
        score += int((skill_overlap / skill_total) * 50)
        
        experience = resume.get("work_experience", [])
        if any("年" in exp for exp in experience):
            score += 20
        
        education = resume.get("education", [])
        if "本科" in education or "硕士" in education:
            score += 20
        
        if resume.get("projects") and "有项目经验" in resume.get("projects", []):
            score += 10
        
        return min(score, 100)

    def _generate_match_reasons(self, resume: Dict, job: Dict) -> list:
        reasons = []
        
        resume_skills = set(resume.get("skills", []))
        job_skills = set(job.get("required_skills", []))
        matched_skills = resume_skills & job_skills
        
        if matched_skills:
            reasons.append(f"技能匹配: {', '.join(matched_skills)}")
        else:
            reasons.append("技能需要进一步评估")
        
        education = resume.get("education", [])
        if education:
            reasons.append(f"学历背景: {', '.join(education)}")
        
        experience = resume.get("work_experience", [])
        if experience:
            reasons.append(f"工作经验: {', '.join(experience)}")
        
        return reasons

    def _get_match_level(self, score: int) -> str:
        if score >= 80:
            return "高度匹配"
        elif score >= 60:
            return "基本匹配"
        elif score >= 40:
            return "部分匹配"
        else:
            return "匹配度较低"
