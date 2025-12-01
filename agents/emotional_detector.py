from agents.base_agent import Agent
from tools.expense_tool import ExpenseTool
from utils.analysis_utils import AnalysisUtils

class EmotionalSpendingAgent(Agent):
    def __init__(self):
        super().__init__("Emotional Detector")

    def process(self, message, context):
        user_id = context.get("user_id", "1")
        expenses = ExpenseTool.get_expenses(user_id)
        emotional = AnalysisUtils.detect_emotional_spending(expenses)
        
        if not emotional:
            return "No emotional spending detected."
            
        return "⚠️ **Emotional-Spending Indicator**:\n" + "\n".join([f"- {e}" for e in emotional])
