# Financial Autopilot Agent 🤖💸

**The Intelligent Multi-Agent System for Personal Finance.**

> *Built for the Kaggle AI Agents Intensive 2025.*

---

## 📖 Overview

Financial Autopilot is a local, privacy-first multi-agent system designed to act as your personal CFO. Unlike standard expense trackers that just log data, this system **thinks, plans, and negotiates** on your behalf.

It uses a swarm of specialized AI agents to:
- **Analyze** your spending psychology ("The Impulsive Spender" vs "The Planner").
- **Simulate** future scenarios ("What if I cut dining out by 20%?").
- **Detect** emotional spending patterns (Stress shopping, Late-night splurges).
- **Gamify** good habits with streaks and badges.

Everything runs **100% locally** using Python and SQLite. No external APIs, no data leaks.

---

## 🏗️ Architecture

The system follows a **Hub-and-Spoke Multi-Agent Architecture**:

```mermaid
graph TD
    User[User] --> Orchestrator[Orchestrator Agent]
    
    subgraph "Intelligence Layer"
        Orchestrator -->|Profile| Personality[Financial Personality]
        Orchestrator -->|Simulate| Simulator[Scenario Simulator]
        Orchestrator -->|Detect| Emotional[Emotional Detector]
        Orchestrator -->|Track| Habits[Habit Tracker]
    end
    
    subgraph "Action Layer"
        Orchestrator -->|Log| Tracker[Expense Tracker]
        Orchestrator -->|Plan| Optimizer[Optimization Planner]
        Orchestrator -->|Search| Search[Online Intelligence]
    end
    
    Tracker --> DB[(SQLite Database)]
    Optimizer -.->|Negotiate| Negotiation[Negotiation Unit]
```

### Key Components

- **Orchestrator**: The central brain. It parses natural language (including slang/messy text) and routes tasks to the right specialist. It also maintains an **Audit Dashboard** to track agent performance.
- **Financial Personality Agent**: Builds a psychological profile of the user based on spending habits.
- **Scenario Simulator**: A "What-If" engine that projects the impact of lifestyle changes on your long-term goals.
- **Emotional Detector**: Uses heuristic analysis to flag potential stress-spending or impulse buys.
- **Online Intelligence**: A simulated search engine that finds real-world deals and alternatives to help you save.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher.

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/financial-autopilot.git
   cd financial-autopilot
   ```

2. **Install dependencies**:
   ```bash
   pip install fastapi uvicorn requests
   ```

### Running the Demo

We have included a comprehensive demo script that showcases all agent capabilities in a single session.

```bash
python demo.py
```

This will:
1. Start the local tool server.
2. Run a series of simulated user interactions (logging expenses, asking for advice, running simulations).
3. Display the **Agent Intelligence Audit** at the end.

---

## 💡 Usage Examples

**1. Logging Messy Expenses**
> *User*: "bhai 200 food"
> *Agent*: "Logged: INR 200.0 (food)."

**2. Emotional Spending Detection**
> *User*: "Do I have any emotional spending?"
> *Agent*: "⚠️ Emotional-Spending Indicator: Late night spend (11PM-3AM): late night party (2500.0)"

**3. What-If Simulation**
> *User*: "What if I cut food by 20%?"
> *Agent*: "🎯 Goal Impact: With ₹400 extra savings, you could reach your goals ~15% faster."

---

## 🏆 Why This Project?

This project demonstrates the power of **Agentic AI** in a domain that affects everyone: money. By moving beyond simple logging to **psychological insight and proactive simulation**, it provides real value.

- **Privacy-First**: Your financial data never leaves your machine.
- **Resilient**: Handles slang, typos, and messy input gracefully.
- **Transparent**: Every decision is logged in the Agent Audit trail.

---

**License**: MIT
