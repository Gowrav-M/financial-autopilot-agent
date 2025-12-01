from datetime import datetime
from agents.base_agent import Agent
from utils.parsers import NLPParser
from tools.expense_tool import ExpenseTool

class ExpenseTrackerAgent(Agent):
    def __init__(self):
        super().__init__("Expense Tracker")
        self.parser = NLPParser()

    def process(self, message, context):
        parsed = self.parser.parse_expense(message)
        if not parsed:
            return "Could not parse expense."
            
        try:
            result = ExpenseTool.log_expense(
                user_id=context.get("user_id", "1"),
                amount=parsed['amount'],
                currency=parsed['currency'],
                category=parsed['category'],
                description=parsed['description'],
                date=datetime.now().strftime("%Y-%m-%d")
            )
            return f"Logged: {result['currency']} {result['amount']} ({result['category']})."
        except Exception as e:
            return f"Error: {e}"
