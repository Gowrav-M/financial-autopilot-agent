import sqlite3
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from datetime import date

app = FastAPI(title="Expense Tool Server")

DB_FILE = "expenses.db"

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            date TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            category TEXT NOT NULL,
            monthly_limit REAL NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            name TEXT NOT NULL,
            target_amount REAL NOT NULL,
            target_date TEXT NOT NULL,
            current_saved REAL DEFAULT 0
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_profile (
            user_id TEXT PRIMARY KEY,
            data TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Initialize DB on startup
init_db()

# --- User Profile ---

class UserProfileUpdate(BaseModel):
    user_id: str
    data: str # JSON string

@app.get("/profile/{user_id}")
def get_profile(user_id: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT data FROM user_profile WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {"user_id": user_id, "data": row['data']}
    return {"user_id": user_id, "data": "{}"}

@app.post("/profile")
def update_profile(profile: UserProfileUpdate):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT OR REPLACE INTO user_profile (user_id, data) VALUES (?, ?)", (profile.user_id, profile.data))
    conn.commit()
    conn.close()
    return {"message": "Profile updated"}

# Pydantic models
class ExpenseCreate(BaseModel):
    user_id: str
    amount: float
    currency: str
    category: str
    description: Optional[str] = None
    date: str  # ISO format YYYY-MM-DD

class ExpenseUpdate(BaseModel):
    amount: Optional[float] = None
    currency: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    date: Optional[str] = None

class Expense(ExpenseCreate):
    id: int

class BudgetCreate(BaseModel):
    user_id: str
    category: str
    monthly_limit: float

class Budget(BudgetCreate):
    id: int

class GoalCreate(BaseModel):
    user_id: str
    name: str
    target_amount: float
    target_date: str

class GoalUpdate(BaseModel):
    current_saved: Optional[float] = None

class Goal(GoalCreate):
    id: int
    current_saved: float

# --- Expenses ---

@app.post("/expenses", response_model=Expense)
def create_expense(expense: ExpenseCreate):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO expenses (user_id, amount, currency, category, description, date) VALUES (?, ?, ?, ?, ?, ?)',
        (expense.user_id, expense.amount, expense.currency, expense.category, expense.description, expense.date)
    )
    conn.commit()
    expense_id = cursor.lastrowid
    conn.close()
    return {**expense.dict(), "id": expense_id}

@app.get("/expenses", response_model=List[Expense])
def list_expenses(
    user_id: Optional[str] = None,
    category: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM expenses WHERE 1=1"
    params = []

    if user_id:
        query += " AND user_id = ?"
        params.append(user_id)
    if category:
        query += " AND category = ?"
        params.append(category)
    if start_date:
        query += " AND date >= ?"
        params.append(start_date)
    if end_date:
        query += " AND date <= ?"
        params.append(end_date)

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.put("/expenses/{expense_id}", response_model=Expense)
def update_expense(expense_id: int, expense_update: ExpenseUpdate):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
    existing = cursor.fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Expense not found")
    
    update_data = expense_update.dict(exclude_unset=True)
    if not update_data:
        conn.close()
        return dict(existing)

    set_clause = ", ".join([f"{key} = ?" for key in update_data.keys()])
    values = list(update_data.values())
    values.append(expense_id)

    cursor.execute(f"UPDATE expenses SET {set_clause} WHERE id = ?", values)
    conn.commit()
    
    cursor.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
    updated = cursor.fetchone()
    conn.close()
    return dict(updated)

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Expense not found")
    conn.commit()
    conn.close()
    return {"message": "Expense deleted successfully"}

# --- Budgets ---

@app.post("/budgets", response_model=Budget)
def set_budget(budget: BudgetCreate):
    conn = get_db_connection()
    cursor = conn.cursor()
    # Check if budget exists for category
    cursor.execute("SELECT id FROM budgets WHERE user_id = ? AND category = ?", (budget.user_id, budget.category))
    existing = cursor.fetchone()
    
    if existing:
        cursor.execute("UPDATE budgets SET monthly_limit = ? WHERE id = ?", (budget.monthly_limit, existing['id']))
        budget_id = existing['id']
    else:
        cursor.execute(
            'INSERT INTO budgets (user_id, category, monthly_limit) VALUES (?, ?, ?)',
            (budget.user_id, budget.category, budget.monthly_limit)
        )
        budget_id = cursor.lastrowid
    
    conn.commit()
    conn.close()
    return {**budget.dict(), "id": budget_id}

@app.get("/budgets", response_model=List[Budget])
def get_budgets(user_id: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM budgets WHERE user_id = ?", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

# --- Goals ---

@app.post("/goals", response_model=Goal)
def set_goal(goal: GoalCreate):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO goals (user_id, name, target_amount, target_date, current_saved) VALUES (?, ?, ?, ?, 0)',
        (goal.user_id, goal.name, goal.target_amount, goal.target_date)
    )
    conn.commit()
    goal_id = cursor.lastrowid
    conn.close()
    return {**goal.dict(), "id": goal_id, "current_saved": 0}

@app.get("/goals", response_model=List[Goal])
def get_goals(user_id: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM goals WHERE user_id = ?", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.put("/goals/{goal_id}", response_model=Goal)
def update_goal(goal_id: int, goal_update: GoalUpdate):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM goals WHERE id = ?", (goal_id,))
    existing = cursor.fetchone()
    if not existing:
        conn.close()
        raise HTTPException(status_code=404, detail="Goal not found")
    
    if goal_update.current_saved is not None:
        cursor.execute("UPDATE goals SET current_saved = ? WHERE id = ?", (goal_update.current_saved, goal_id))
        conn.commit()
    
    cursor.execute("SELECT * FROM goals WHERE id = ?", (goal_id,))
    updated = cursor.fetchone()
    conn.close()
    return dict(updated)

# --- Reports ---

class ReportCreate(BaseModel):
    filename: str
    content: str

@app.post("/reports")
def write_report(report: ReportCreate):
    import os
    if not os.path.exists("reports"):
        os.makedirs("reports")
    
    filepath = os.path.join("reports", report.filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report.content)
    
    return {"message": f"Report saved to {filepath}", "path": filepath}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
