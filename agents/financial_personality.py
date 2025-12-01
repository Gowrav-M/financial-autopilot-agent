from agents.base_agent import Agent
from tools.expense_tool import ExpenseTool
from utils.analysis_utils import AnalysisUtils

class FinancialPersonalityAgent(Agent):
    def __init__(self):
        super().__init__("Financial Personality")

    def process(self, message, context):
        user_id = context.get("user_id", "1")
        expenses = ExpenseTool.get_expenses(user_id)
        
        habits = AnalysisUtils.learn_habits(expenses)
        emotional = AnalysisUtils.detect_emotional_spending(expenses)
        
        personality = "The Balanced Planner"
        traits = []
        
        if len(emotional) > 2:
            personality = "The Impulsive Spender"
            traits.append("High emotional reactivity")
        elif any("coffee" in h for h in habits):
            personality = "The Coffee Connoisseur"
            traits.append("Routine-driven")
        elif any("food" in h for h in habits):
            personality = "The Foodie"
            traits.append("Experience-oriented")
            
        return f"""🧬 **Your Financial Twin**: "{personality}"
- Traits: {', '.join(traits)}
- Risk Level: {'High' if 'Impulsive' in personality else 'Medium'}
- Emotional Triggers: {len(emotional)} detected
"""
