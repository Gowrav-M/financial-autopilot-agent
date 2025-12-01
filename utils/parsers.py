import re
import json
import os

class Categorizer:
    def __init__(self):
        self.category_map = self._load_map()
        self.common_merchants = {
            "swiggy": "food", "zomato": "food", "uber": "transport", "ola": "transport",
            "amazon": "shopping", "flipkart": "shopping", "netflix": "entertainment",
            "spotify": "entertainment", "starbucks": "food", "mcdonalds": "food",
            "shell": "transport", "bp": "transport", "jio": "bills", "airtel": "bills"
        }

    def _load_map(self):
        # In a real app, load from file. For now, use hardcoded defaults if file missing.
        try:
            with open("data/category_map.json", "r") as f:
                return json.load(f)
        except:
            return {}

    def categorize(self, text):
        text = text.lower()
        # 1. Check known merchants
        for merchant, cat in self.common_merchants.items():
            if merchant in text:
                return cat
        
        # 2. Check keywords
        if any(w in text for w in ["food", "lunch", "dinner", "burger", "pizza", "coffee"]): return "food"
        if any(w in text for w in ["cab", "taxi", "bus", "train", "flight", "fuel", "petrol"]): return "transport"
        if any(w in text for w in ["movie", "game", "party", "fun"]): return "entertainment"
        if any(w in text for w in ["clothes", "shoe", "bag", "buy"]): return "shopping"
        if any(w in text for w in ["bill", "rent", "recharge", "wifi"]): return "bills"
        
        return "misc"

class NLPParser:
    def __init__(self):
        self.categorizer = Categorizer()
        self.synonyms = {
            "food": ["swiggy", "zomato", "lunch", "dinner", "breakfast", "snack", "burger", "pizza", "bhai", "khana"],
            "transport": ["uber", "ola", "rapido", "cab", "taxi", "bus", "metro", "auto", "gadi"],
            "shopping": ["amazon", "flipkart", "myntra", "clothes", "shoes", "bought", "purchase"],
            "entertainment": ["movie", "netflix", "prime", "party", "fun"],
            "bills": ["rent", "electricity", "wifi", "mobile", "recharge"]
        }

    def parse_expense(self, text):
        text = text.lower()
        
        # 1. Extract Amount (handle "2k", "1.5k")
        amount = 0
        amount_match = re.search(r'(\d+(\.\d+)?)(k)?', text)
        if amount_match:
            val = float(amount_match.group(1))
            if amount_match.group(3) == 'k':
                val *= 1000
            amount = val
            
        if amount == 0:
            return None

        # 2. Extract Category/Merchant
        category = "misc"
        # Check explicit synonyms first
        for cat, keywords in self.synonyms.items():
            if any(k in text for k in keywords):
                category = cat
                break
        
        if category == "misc":
            category = self.categorizer.categorize(text)

        # 3. Clean Description
        # Remove numbers and common words to leave description
        desc = re.sub(r'\d+(k)?', '', text)
        desc = re.sub(r'\b(spent|on|for|in|at|rs|inr)\b', '', desc).strip()
        
        return {
            "amount": amount,
            "category": category,
            "description": desc if desc else category,
            "currency": "INR"
        }
