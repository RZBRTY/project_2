from .base_agent import BaseAgent
from typing import Dict, Any


class DecisionRecommendationAgent(BaseAgent):
    def __init__(self):
        super().__init__("决策推荐Agent")

    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        self.log("开始决策推理...")
        
        parsed_resume = input_data.get("parsed_resume", {})
        match_data = input_data.get("match_data", {})
        evaluation_data = input_data.get("evaluation_data", {})
        
        self.log("进行长链推理分析...")
        reasoning_chain = self._long_chain_reasoning(parsed_resume, match_data, evaluation_data)
        
        recommendation = self._generate_recommendation(reasoning_chain)
        
        self.log("决策推荐完成")
        return {
            "agent": self.name,
            "status": "success",
            "data": {
                "reasoning_chain": reasoning_chain,
                "recommendation": recommendation
            }
        }

    def _long_chain_reasoning(self, resume: Dict, match: Dict, evaluation: Dict) -> list:
        chain = []
        
        match_score = match.get("match_score", 0)
        chain.append(f"步骤1: 简历匹配度分析 - 匹配得分 {match_score}分，属于{match.get('match_level', '未知')}")
        
        reasons = match.get("match_reasons", [])
        for reason in reasons:
            chain.append(f"  - {reason}")
        
        eval_scores = evaluation.get("dimension_scores", {})
        overall_score = evaluation.get("overall_score", 0)
        chain.append(f"步骤2: 面试表现分析 - 综合得分 {overall_score}分")
        
        for dimension, score in eval_scores.items():
            level = "优秀" if score >= 80 else "良好" if score >= 60 else "待提升"
            chain.append(f"  - {dimension}: {score}分 ({level})")
        
        chain.append("步骤3: 发展潜力分析")
        skills = resume.get("skills", [])
        if len(skills) >= 3:
            chain.append("  - 技能栈丰富，具有较强的学习能力")
        elif len(skills) >= 1:
            chain.append("  - 有一定技能基础，有培养潜力")
        else:
            chain.append("  - 技能有待验证，需要在工作中观察")
        
        education = resume.get("education", [])
        if "硕士" in education or "博士" in education:
            chain.append("  - 学历背景优秀，理论基础扎实")
        
        chain.append("步骤4: 风险评估")
        if overall_score < 60:
            chain.append("  - 面试表现一般，存在一定录用风险")
        elif match_score < 60:
            chain.append("  - 简历匹配度一般，可能需要较长适应期")
        else:
            chain.append("  - 综合表现良好，风险较低")
        
        return chain

    def _generate_recommendation(self, reasoning_chain: list) -> Dict:
        match_score = 0
        overall_score = 0
        
        for step in reasoning_chain:
            if "匹配得分" in step:
                import re
                match = re.search(r"匹配得分 (\d+)分", step)
                if match:
                    match_score = int(match.group(1))
            if "综合得分" in step:
                import re
                match = re.search(r"综合得分 (\d+)分", step)
                if match:
                    overall_score = int(match.group(1))
        
        total_score = (match_score * 0.4) + (overall_score * 0.6)
        
        if total_score >= 75:
            decision = "强烈推荐录用"
            salary_suggestion = "薪资范围: 市场价位 + 10%-20%"
        elif total_score >= 60:
            decision = "推荐录用"
            salary_suggestion = "薪资范围: 市场价位"
        elif total_score >= 45:
            decision = "待定，建议复试"
            salary_suggestion = "薪资范围: 市场价位 - 5%-10%"
        else:
            decision = "不推荐录用"
            salary_suggestion = "暂不考虑"
        
        probation_focus = []
        if total_score >= 60:
            probation_focus.append("关注团队融入情况")
            probation_focus.append("验证实际动手能力")
            probation_focus.append("培养公司文化认同感")
        
        return {
            "decision": decision,
            "total_score": int(total_score),
            "salary_suggestion": salary_suggestion,
            "probation_focus": probation_focus,
            "confidence": "高" if total_score >= 70 else "中" if total_score >= 50 else "低"
        }
