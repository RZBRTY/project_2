from .base_agent import BaseAgent
from typing import Dict, Any


class InterviewQuestionAgent(BaseAgent):
    def __init__(self):
        super().__init__("面试问题生成Agent")

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.log("开始生成面试问题...")
        
        parsed_resume = input_data.get("parsed_resume", {})
        job_requirements = input_data.get("job_requirements", {})
        match_data = input_data.get("match_data", {})
        
        questions = self._generate_questions(parsed_resume, job_requirements, match_data)
        
        self.log(f"生成了 {len(questions)} 个面试问题")
        return {
            "agent": self.name,
            "status": "success",
            "data": {
                "questions": questions
            }
        }

    def _generate_questions(self, resume: Dict, job: Dict, match_data: Dict) -> list:
        questions = []
        
        skills = resume.get("skills", [])
        if skills:
            questions.append({
                "type": "技术",
                "question": f"请详细介绍你在 {skills[0]} 方面的项目经验和技术深度？"
            })
        
        if len(skills) > 1:
            questions.append({
                "type": "技术",
                "question": f"请对比一下 {skills[0]} 和 {skills[1]} 的技术选型和适用场景？"
            })
        
        questions.append({
            "type": "行为",
            "question": "请描述一个你参与过的最具挑战性的项目，你在其中扮演了什么角色，遇到了什么困难，如何解决的？"
        })
        
        questions.append({
            "type": "情景",
            "question": "如果团队成员对你的技术方案有不同意见，你会如何处理？"
        })
        
        questions.append({
            "type": "行为",
            "question": "请描述一次你在紧迫时间内完成任务的经历，你是如何规划和执行的？"
        })
        
        questions.append({
            "type": "情景",
            "question": "如果你发现线上出现了一个严重的bug，但你不确定原因，你会如何排查和处理？"
        })
        
        job_desc = job.get("description", "")
        if "团队" in job_desc or "协作" in job_desc:
            questions.append({
                "type": "行为",
                "question": "请分享一次你与团队成员密切协作完成目标的经历，你们是如何分工和沟通的？"
            })
        
        return questions
