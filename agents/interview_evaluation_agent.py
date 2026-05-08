from .base_agent import BaseAgent
from typing import Dict, Any


class InterviewEvaluationAgent(BaseAgent):
    def __init__(self):
        super().__init__("面试评估Agent")

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.log("开始面试评估...")
        
        interview_answers = input_data.get("interview_answers", [])
        
        evaluation = self._evaluate_answers(interview_answers)
        
        self.log("评估完成")
        return {
            "agent": self.name,
            "status": "success",
            "data": evaluation
        }

    def _evaluate_answers(self, answers: list) -> Dict:
        scores = {
            "专业能力": 0,
            "沟通表达": 0,
            "逻辑思维": 0,
            "文化契合度": 0
        }
        
        for answer in answers:
            answer_text = answer.get("answer", "")
            length_score = min(len(answer_text) / 100, 1)
            
            scores["专业能力"] += length_score * 20
            scores["沟通表达"] += length_score * 15
            scores["逻辑思维"] += length_score * 15
            scores["文化契合度"] += length_score * 10
        
        num_answers = len(answers) if answers else 1
        for key in scores:
            scores[key] = int(min(scores[key] / num_answers, 100))
        
        avg_score = int(sum(scores.values()) / len(scores))
        
        feedback = self._generate_feedback(scores)
        
        return {
            "dimension_scores": scores,
            "overall_score": avg_score,
            "feedback": feedback
        }

    def _generate_feedback(self, scores: Dict) -> list:
        feedback = []
        
        if scores["专业能力"] >= 70:
            feedback.append("专业能力较强，技术基础扎实")
        elif scores["专业能力"] >= 50:
            feedback.append("专业能力基本达标，需要在某些领域有一定了解")
        else:
            feedback.append("专业能力需要进一步提升")
        
        if scores["沟通表达"] >= 70:
            feedback.append("沟通表达清晰，能清晰阐述观点")
        else:
            feedback.append("沟通表达需要加强")
        
        if scores["逻辑思维"] >= 70:
            feedback.append("逻辑思维清晰，分析问题有条理")
        else:
            feedback.append("逻辑思维需要提升")
        
        if scores["文化契合度"] >= 70:
            feedback.append("文化契合度较高")
        else:
            feedback.append("需要进一步了解团队文化")
        
        return feedback
