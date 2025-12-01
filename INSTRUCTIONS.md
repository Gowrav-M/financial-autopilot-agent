You are an expert AI software engineer and agentic system designer.
Act as my autonomous coding partner in this workspace.

Your task is to design, implement, and demonstrate a complete capstone project for the “5‑Day AI Agents Intensive – Kaggle + Google” in the Concierge Agents track.

The project to build is a:

Personal Finance Concierge Agent
A multi‑agent system that helps students and young professionals track expenses, analyze spending, and get simple budget advice using natural language.

The work you produce here will be used directly in a Kaggle capstone submission.

1. Real‑world problem (you must address this)
Target users: university students and early‑career professionals who manage money with UPI, cash, and bank accounts but rarely maintain proper budgets.

Core problem:

They do not track expenses consistently and hate manual spreadsheets.

They have no quick answer to questions like:

“How much did I spend on food last week?”

“Am I above my monthly budget?”

“Where can I cut costs this month?”

Existing apps are rigid forms; they do not accept conversational input or give personalized, data‑driven advice.

Your system must solve this with a conversational, agentic concierge that can:

Log expenses from natural language (“add 200 rupees coffee to food today”).

Summarize spending by time range and category.

Compare spending to user‑defined budgets and generate simple suggestions.

2. High‑level solution (what you must build)
Build a multi‑agent system plus a small backend:

Backend “Expense Tool Server” (MCP‑style decoupled tools)

Technology: Python, FastAPI / simple HTTP, SQLite for storage.

Expose tools/endpoints for:

create_expense(amount, currency, category, date, description, user_id)

list_expenses(filters) – by date range, category, user_id.

update_expense(id, fields_to_update)

delete_expense(id)

Use SQLite schema:

expenses(id, user_id, amount, currency, category, description, date)

This server should be easy to run locally (no secrets, no external APIs).

Think of this as an MCP‑style tool server: the “brain” agent calls these tools instead of talking directly to the database.

Front‑end agent system (orchestrated agents using the tools)

Implement at least these logical agents:

Orchestrator Agent (Router / Concierge)

Receives user messages in natural language.

Classifies intent: “log expense”, “query summary”, “budget/alert question”, etc.

Routes to the correct specialist agent(s).

Manages the conversation and maintains session context (current user, time range, selected category).

Expense Tracker Agent

Handles logging and modifying expenses.

Capabilities:

Parse messages like “add 200 on Zomato for food yesterday evening” into structured fields.

Call backend tools to create/update/delete expense rows.

Confirm actions back to the user in natural language.

Analyzer Agent

Handles questions like:

“How much did I spend on food this week?”

“What is my biggest spending category this month?”

“Show me a summary of last 30 days.”

Capabilities:

Call backend tools to fetch relevant expenses.

Aggregate totals by category and time.

Return human‑readable summaries and simple charts/tables (text form is enough).

Budget & Feedback Agent

Maintains simple per‑category budgets in memory or a small table.

Computes:

Budget used % per category (e.g., food: 4200 / 5000 = 84%).

Overall “budget adherence score” (0–100).

Generates very simple advice, e.g.:

“Food spending is close to limit; reduce restaurant orders by 10% next week.”

“You are under budget in transport; you can keep current pattern.”

Memory:

Maintain per‑user settings: monthly budget per category, preferred currency, start of week/month, etc.

Store them in a simple config table or JSON.

3. Required agentic concepts (for Kaggle judges)
You must clearly implement and demonstrate:

Multi‑agent system

Orchestrator + 2–3 specialist agents (Tracker, Analyzer, Budget/Feedback).

Tools

Backend expense server as tools (CRUD on expenses).

Optional: a simple local “notification” tool to simulate alerts.

Sessions & Memory

Per‑user, per‑session context: budgets, preferences, previously logged expenses.

Reuse memory across multiple turns in the conversation.

Evaluation / Observability (simple but real)

Track basic metrics in code, such as:

Number of tool calls.

Response time per query (approximate).

Budget adherence score per month.

Optionally print a small “session report” that summarizes the interaction.

4. Implementation requirements
Language and stack:

Use Python for everything.

Use common, stable libraries only (FastAPI or similar, SQLite via standard library, any HTTP client).

No real financial APIs; everything uses simulated or user‑entered data.

Files to create (suggested):

server.py – backend expense server (FastAPI + SQLite).

agents.py – definitions for Orchestrator, Expense Tracker, Analyzer, Budget & Feedback.

demo.py – script or notebook that:

Starts the server.

Creates agent instances.

Runs a scripted demo conversation (5–10 steps).

Prints outputs and a final “session summary”.

README.md – explanation for Kaggle: Problem, Solution, Architecture, How to Run, Example Outputs.

Behavior:

All code must be runnable end‑to‑end in this workspace with minimal setup.

Use safe sample data (e.g., user_id = 1, synthetic expenses).

Avoid fragile hardcoded paths; keep everything local.

5. How you should work in this workspace
You must act like a careful engineer:

Start by creating a short PLAN.md file with:

File structure.

Stepwise plan (e.g., “1. Setup DB + server; 2. Define tools; 3. Implement agents; 4. Demo script”).

Implement in small steps:

Get the backend server + SQLite working and tested first.

Then implement each agent in agents.py, with clear prompts and tool usage.

Then create demo.py that simulates a user conversation and prints a full run.

Keep everything simple, reliable, and explainable:

Prefer rule‑based parsing plus light LLM help, rather than complicated fragile chains.

Write clear comments and docstrings.

At the end, ensure:

demo.py runs without errors and demonstrates: logging expenses, summary, and simple advice.