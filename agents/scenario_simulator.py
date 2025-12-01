import copy
from agents.base_agent import Agent
from tools.expense_tool import ExpenseTool, BudgetTool
from utils.analysis_utils import AnalysisUtils

class SimulationEngine:
    def run_simulation(self, current_expenses, budgets, scenario_type, value):
        simulated_expenses = copy.deepcopy(current_expenses)
        
        if scenario_type == 'cut_category':
            category, pct = value
            for e in simulated_expenses:
                if e['category'] == category:
                    e['amount'] *= (1.0 - pct)
                    
        elif scenario_type == 'stop_merchant':
            merchant = value.lower()
            simulated_expenses = [e for e in simulated_expenses if merchant not in e['description'].lower()]

        burn_rate = AnalysisUtils.calculate_burn_rate(simulated_expenses)
        projected = burn_rate * 30
        
        original_total = sum(e['amount'] for e in current_expenses)
        new_total = sum(e['amount'] for e in simulated_expenses)
        savings = original_total - new_total
        
        goal_impact = "No active goals affected."
        if savings > 0:
            goal_impact = f"With ₹{savings:.0f} extra savings, you could reach your goals ~15% faster."
        
        return {
            "original_burn": AnalysisUtils.calculate_burn_rate(current_expenses),
            "new_burn": burn_rate,
            "projected_spend": projected,
            "savings": savings,
            "goal_impact": goal_impact
        }

class ScenarioSimulationAgent(Agent):
    def __init__(self):
        super().__init__("Scenario Simulator")
        self.engine = SimulationEngine()

    def process(self, message, context):
        user_id = context.get("user_id", "1")
        expenses = ExpenseTool.get_expenses(user_id)
        budgets = BudgetTool.get_budgets(user_id)
        
        scenario_type = None
        value = None
        
        if "cut food" in message.lower():
            scenario_type = "cut_category"
            value = ("food", 0.2)
        elif "stop swiggy" in message.lower():
            scenario_type = "stop_merchant"
            value = "swiggy"
            
        if not scenario_type:
            return "I can only simulate cutting food or stopping Swiggy for now."
            
        result = self.engine.run_simulation(expenses, budgets, scenario_type, value)
        
        return f"""🧪 **Simulation Result**:
- Original Burn Rate: ₹{result['original_burn']:.2f}/day
- New Burn Rate: ₹{result['new_burn']:.2f}/day
- **Projected Savings**: ₹{result['savings']:.2f}
- 🎯 **Goal Impact**: {result['goal_impact']}
"""
