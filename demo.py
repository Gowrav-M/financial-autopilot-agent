import subprocess
import time
import sys
import os
from agents.orchestrator import OrchestratorAgent

def run_demo():
    print("==================================================================")
    print("   FINANCIAL AUTOPILOT - NEXT GEN COMPETITION EDITION")
    print("==================================================================\n")
    
    # 0. Reset Database
    if os.path.exists("expenses.db"):
        os.remove("expenses.db")
        print("[System] Cleared previous database.")

    # 1. Start Server
    print("[System] Starting Tool Server...")
    server_process = subprocess.Popen(
        [sys.executable, "server.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    time.sleep(5) # Wait for startup

    if server_process.poll() is not None:
        print("[System] Error: Server failed to start.")
        return

    print("[System] Server started successfully.")
    
    # 2. Initialize System
    orchestrator = OrchestratorAgent()
    
    # 3. Define Scenarios
    scenarios = [
        # --- 1. Robust NLP (Messy Input) ---
        ("bhai 200 food", "Slang input (Hindi/English mix)."),
        ("spent 500 uber today", "Casual sentence input."),
        ("bro I wasted 1200 on food 😭", "Emotional messy input with emoji."),
        ("coffee 450 morning", "Short-hand input."),
        
        # --- 2. Emotional Spending Detection ---
        ("Late night party 2500", "Triggering emotional detection (Late Night)."),
        ("Do I have any emotional spending?", "Asking Emotional Spending Agent."),
        
        # --- 3. Habit & Routine Learning ---
        ("Coffee 450", "Morning routine trigger 1."),
        ("Coffee 450", "Morning routine trigger 2."),
        ("Coffee 450", "Morning routine trigger 3."),
        ("Check my habit streaks", "Asking Habit Tracker Agent."),
        
        # --- 4. Financial Twin & Personality ---
        ("What is my financial personality?", "Asking Financial Personality Agent."),
        
        # --- 5. What-If Simulation ---
        ("What if I cut food by 20%?", "Running Scenario Simulator."),
        
        # --- 6. Optimization & Negotiation ---
        ("How can I optimize my spending?", "Triggering Optimization + Agent Negotiation."),
        
        # --- 7. Online Search (Enriched) ---
        ("Find cheap lunch options", "Checking enriched search results."),
    ]

    print("\n[Session Start]\n")
    
    for user_msg, context in scenarios:
        print(f"\n>>> User: {user_msg}")
        print(f"    (Context: {context})")
        try:
            response = orchestrator.process(user_msg)
            print(f"🤖 Agent:\n{response}")
        except Exception as e:
            print(f"❌ Error: {e}")
        time.sleep(1)

    # 4. Reasoning Trace
    print("\n" + "="*50)
    print("   🧠 AGENT REASONING TRACE")
    print("="*50)
    trace = orchestrator.get_trace()
    for t in trace:
        print(f"[{t['step']}] {t['intent'].upper()} -> {t['agent']} ({t['duration']})")
        print(f"    \"{t['message']}\"")
        
    # 5. Agent Audit
    orchestrator.print_audit_dashboard()

    # 5. Cleanup
    print("\n[System] Stopping server...")
    server_process.terminate()
    server_process.wait()
    print("[System] Demo Complete.")

if __name__ == "__main__":
    run_demo()
