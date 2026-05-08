from .base_agent import BaseAgent
from typing import Dict, Any
import re


class ResumeParserAgent(BaseAgent):
    def __init__(self):
        super().__init__("简历解析Agent")

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.log("开始解析简历...")
        
        resume_text = input_data.get("resume_text", "")
        
        parsed_data = {
            "name": self._extract_name(resume_text),
            "education": self._extract_education(resume_text),
            "work_experience": self._extract_work_experience(resume_text),
            "skills": self._extract_skills(resume_text),
            "projects": self._extract_projects(resume_text)
        }
        
        self.log("简历解析完成")
        return {
            "agent": self.name,
            "status": "success",
            "data": parsed_data
        }

    def _extract_name(self, text: str) -> str:
        name_pattern = r"姓名[：:]\s*(\w+)"
        match = re.search(name_pattern, text)
        return match.group(1) if match else "未知"

    def _extract_education(self, text: str) -> list:
        education = []
        if "本科" in text:
            education.append("本科")
        if "硕士" in text:
            education.append("硕士")
        if "博士" in text:
            education.append("博士")
        return education if education else ["未提及"]

    def _extract_work_experience(self, text: str) -> list:
        experience = []
        years = re.findall(r"(\d+)年", text)
        if years:
            total_years = sum(int(y) for y in years[:3])
            experience.append(f"约{min(total_years, 10)}年工作经验")
        return experience if experience else ["未提及"]

    def _extract_skills(self, text: str) -> list:
        skill_keywords = ["Python", "Java", "C++", "JavaScript", "React", "Vue", 
                         "MySQL", "PostgreSQL", "Redis", "Docker", "Kubernetes",
                         "机器学习", "深度学习", "数据分析"]
        skills = [skill for skill in skill_keywords if skill in text]
        return skills if skills else ["未提及"]

    def _extract_projects(self, text: str) -> list:
        projects = []
        if "项目" in text:
            projects.append("有项目经验")
        return projects if projects else ["未提及"]
