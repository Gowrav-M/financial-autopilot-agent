import json
import urllib.request
import urllib.parse

SERVER_URL = "http://127.0.0.1:8000"

class ToolServerClient:
    @staticmethod
    def post(endpoint, data):
        url = f"{SERVER_URL}{endpoint}"
        req = urllib.request.Request(url, method="POST")
        req.add_header('Content-Type', 'application/json')
        data_bytes = json.dumps(data).encode('utf-8')
        with urllib.request.urlopen(req, data=data_bytes) as response:
            return json.loads(response.read().decode('utf-8'))

    @staticmethod
    def get(endpoint, params=None):
        url = f"{SERVER_URL}{endpoint}"
        if params:
            query_string = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
            url += f"?{query_string}"
        with urllib.request.urlopen(url) as response:
            return json.loads(response.read().decode('utf-8'))

class ExpenseTool:
    @staticmethod
    def log_expense(user_id, amount, currency, category, description, date):
        data = {
            "user_id": user_id,
            "amount": amount,
            "currency": currency,
            "category": category,
            "description": description,
            "date": date
        }
        return ToolServerClient.post("/expenses", data)

    @staticmethod
    def get_expenses(user_id):
        return ToolServerClient.get("/expenses", {"user_id": user_id})

class BudgetTool:
    @staticmethod
    def get_budgets(user_id):
        return ToolServerClient.get("/budgets", {"user_id": user_id})
