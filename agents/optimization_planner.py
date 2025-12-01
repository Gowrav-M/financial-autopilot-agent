from agents.base_agent import Agent
from tools.expense_tool import ExpenseTool
from utils.analysis_utils import AnalysisUtils

class OptimizationPlannerAgent(Agent):
    def __init__(self):
        super().__init__("Optimization Planner")

    def process(self, message, context):
        user_id = context.get("user_id", "1")
        expenses = ExpenseTool.get_expenses(user_id)
        habits = AnalysisUtils.learn_habits(expenses)
        opportunities = AnalysisUtils.generate_savings_opportunities(expenses, habits)
        
        return "💡 **Optimization Plan**:\n" + "\n".join([f"- {o}" for o in opportunities])
