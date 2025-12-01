import time
import threading
from agents import WeeklyReporterAgent

class Scheduler:
    def __init__(self):
        self.reporter = WeeklyReporterAgent()
        self.running = False

    def start(self):
        self.running = True
        # In a real app, this would be a separate thread or cron job
        # For demo, we just expose a method to trigger manually
        print("[Scheduler] Background scheduler started.")

    def stop(self):
        self.running = False
        print("[Scheduler] Background scheduler stopped.")

    def trigger_weekly_report(self, user_id):
        print(f"[Scheduler] Triggering weekly report for {user_id}...")
        result = self.reporter.generate_report(user_id)
        print(f"[Scheduler] {result}")
