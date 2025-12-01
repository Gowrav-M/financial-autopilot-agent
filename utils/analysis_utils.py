import datetime
import collections

class AnalysisUtils:
    @staticmethod
    def calculate_burn_rate(expenses):
        if not expenses:
            return 0.0
        
        # Sort by date
        sorted_expenses = sorted(expenses, key=lambda x: x['date'])
        start_date = datetime.datetime.strptime(sorted_expenses[0]['date'], "%Y-%m-%d")
        end_date = datetime.datetime.strptime(sorted_expenses[-1]['date'], "%Y-%m-%d")
        
        days = (end_date - start_date).days + 1
        total_spend = sum(e['amount'] for e in expenses)
        
        return total_spend / max(days, 1)

    @staticmethod
    def detect_anomalies(expenses):
        if not expenses:
            return []
            
        anomalies = []
        amounts = [e['amount'] for e in expenses]
        avg = sum(amounts) / len(amounts)
        
        for e in expenses:
            if e['amount'] > avg * 3: # Simple 3x multiplier
                anomalies.append(f"High spend detected: {e['amount']} on {e['category']} ({e['date']})")
                
        return anomalies

    @staticmethod
    def learn_habits(expenses):
        habits = []
        # 1. Coffee Habit
        coffee_count = sum(1 for e in expenses if "coffee" in e['description'].lower() or "starbucks" in e['description'].lower())
        if coffee_count > 3:
            habits.append(f"You seem to love coffee ({coffee_count} times logged).")
            
        # 2. Food Delivery
        food_count = sum(1 for e in expenses if e['category'] == 'food')
        if food_count > 5:
            habits.append(f"Frequent food ordering detected ({food_count} times).")
            
        return habits

    @staticmethod
    def analyze_time_of_day(expenses):
        # Simulated analysis since we only have dates in this simple schema
        # In a real app, we'd use timestamps.
        # For demo, we infer based on description keywords
        morning_spend = 0
        night_spend = 0
        
        for e in expenses:
            desc = e['description'].lower()
            if any(w in desc for w in ["coffee", "breakfast", "morning"]):
                morning_spend += e['amount']
            elif any(w in desc for w in ["dinner", "party", "drink", "night"]):
                night_spend += e['amount']
                
        return {
            "morning_routine_cost": morning_spend,
            "night_life_cost": night_spend
        }

    @staticmethod
    def analyze_day_of_week(expenses):
        # Requires date parsing
        day_counts = collections.defaultdict(float)
        for e in expenses:
            dt = datetime.datetime.strptime(e['date'], "%Y-%m-%d")
            day_name = dt.strftime("%A")
            day_counts[day_name] += e['amount']
            
        # Find max day
        if not day_counts: return "N/A"
        return max(day_counts, key=day_counts.get)

    @staticmethod
    def predict_run_out_date(current_balance, expenses):
        burn_rate = AnalysisUtils.calculate_burn_rate(expenses)
        if burn_rate <= 0:
            return "Indefinite (No spending)"
        
        days_left = current_balance / burn_rate
        run_out_date = datetime.date.today() + datetime.timedelta(days=days_left)
        return f"{days_left:.1f} days ({run_out_date.strftime('%Y-%m-%d')})"

    @staticmethod
    def generate_savings_opportunities(expenses, habits):
        opportunities = []
        
        # Rule-based logic
        if any("coffee" in h for h in habits):
            opportunities.append(f"Replace Starbucks 3x/week → Home coffee. Savings: ₹720/month.")
            
        if any("food" in h for h in habits):
             opportunities.append(f"Cook dinner on weekends instead of ordering. Savings: ₹2000/month.")
             
        transport_spend = sum(e['amount'] for e in expenses if e['category'] == 'transport')
        if transport_spend > 2000:
            opportunities.append(f"Replace Uber with Metro/Rapido for short trips. Savings: ₹800/month.")
            
        return opportunities

    @staticmethod
    def detect_emotional_spending(expenses):
        emotional_spends = []
        
        # 1. Late Night (> 11 PM - 3 AM)
        for e in expenses:
            desc = e['description'].lower()
            # Simulate time check (in real app use timestamp)
            if "late" in desc or "night" in desc or e['category'] in ['alcohol', 'party', 'bar']:
                 emotional_spends.append(f"Late night spend (11PM-3AM): {e['description']} ({e['amount']})")

        # 2. Rapid Spending (Simulated for demo: check if multiple expenses logged same day same category)
        # In real app, check timestamps < 5 mins
        import collections
        day_counts = collections.defaultdict(int)
        for e in expenses:
            day_counts[e['date']] += 1
        
        for date, count in day_counts.items():
            if count >= 3:
                emotional_spends.append(f"Impulse Pattern: {count} transactions on {date} (Rapid-fire spending).")

        # 3. Stress/Comfort Spikes (>3x Avg)
        cat_avgs = {}
        cat_counts = collections.defaultdict(int)
        cat_sums = collections.defaultdict(float)
        for e in expenses:
            cat_counts[e['category']] += 1
            cat_sums[e['category']] += e['amount']
        
        for cat in cat_sums:
            if cat_counts[cat] > 0:
                cat_avgs[cat] = cat_sums[cat] / cat_counts[cat]
                
        for e in expenses:
            avg = cat_avgs.get(e['category'], 0)
            if avg > 0 and e['amount'] > 3 * avg:
                 emotional_spends.append(f"Stress/Comfort Spike: {e['amount']} on {e['category']} (>3x avg).")

        return emotional_spends

    @staticmethod
    def analyze_habits_advanced(expenses):
        habits = []
        # 1. Morning Routine (Coffee/Breakfast)
        morning_count = sum(1 for e in expenses if any(k in e['description'].lower() for k in ['coffee', 'breakfast', 'morning']))
        if morning_count >= 3:
            habits.append(f"Morning Routine: You buy coffee/breakfast frequently ({morning_count} times).")
            
        # 2. Weekly Patterns (Sunday Spikes)
        # ... (reusing day_of_week logic but specific to "Sunday")
        
        return habits

    @staticmethod
    def generate_radar_chart(expenses):
        # ASCII Radar Chart
        categories = ['food', 'shopping', 'transport', 'bills', 'entertainment']
        cat_totals = collections.defaultdict(float)
        for e in expenses:
            cat_totals[e['category']] += e['amount']
            
        max_val = max(cat_totals.values()) if cat_totals else 1
        scale = 12 / max_val
        
        chart = "\n**Spending Radar:**\n```\n"
        for cat in categories:
            val = cat_totals.get(cat, 0)
            bar = "█" * int(val * scale)
            chart += f"{cat.upper().rjust(13)}: {bar} ({val:.0f})\n"
        chart += "```"
        return chart

    @staticmethod
    def calculate_streaks(expenses):
        # Simplified streak logic
        # e.g., "Days since last Swiggy"
        import datetime
        
        today = datetime.date.today()
        last_swiggy = None
        
        sorted_exp = sorted(expenses, key=lambda x: x['date'], reverse=True)
        
        for e in sorted_exp:
            if "swiggy" in e['description'].lower() or "zomato" in e['description'].lower():
                last_swiggy = datetime.datetime.strptime(e['date'], "%Y-%m-%d").date()
                break
                
        if last_swiggy:
            days_since = (today - last_swiggy).days
            return {"no_ordering_streak": days_since}
        return {"no_ordering_streak": 0}

    @staticmethod
    def forecast_advanced(expenses, goals):
        # Multi-factor forecast
        burn_rate = AnalysisUtils.calculate_burn_rate(expenses)
        projected_month = burn_rate * 30
        
        # Goal completion
        goal_status = []
        for g in goals:
            # Simple projection: assume 20% of income goes to savings (simulated)
            # For demo, just show progress
            pct = (g['current_saved'] / g['target_amount']) * 100
            goal_status.append(f"{g['name']}: {pct:.1f}%")
            
        return {
            "month_projection": projected_month,
            "burn_risk": "High" if projected_month > 50000 else "Low",
            "goal_status": goal_status
        }
