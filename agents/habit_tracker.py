from agents.base_agent import Agent
from tools.expense_tool import ExpenseTool
from utils.analysis_utils import AnalysisUtils

class HabitTrackerAgent(Agent):
    def __init__(self):
        super().__init__("Habit Tracker")

    def process(self, message, context):
        user_id = context.get("user_id", "1")
        expenses = ExpenseTool.get_expenses(user_id)
        habits = AnalysisUtils.analyze_habits_advanced(expenses)
        streaks = AnalysisUtils.calculate_streaks(expenses)
        
        return f"""🏆 **Habit & Routine Insights**:
{chr(10).join(['- ' + h for h in habits])}
- No-Ordering Streak: {streaks['no_ordering_streak']} days
"""
