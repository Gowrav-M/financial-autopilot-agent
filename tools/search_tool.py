class SearchEngine:
    def __init__(self):
        self.mock_db = {
            "iphone": [
                {"title": "iPhone 15 - Apple India", "price": "₹79,900", "source": "Apple Store", "link": "apple.com", "deal_score": "9.8/10"},
                {"title": "Buy Apple iPhone 15 (128 GB) - Black", "price": "₹72,999", "source": "Flipkart", "link": "flipkart.com", "deal_score": "9.5/10"},
                {"title": "Apple iPhone 15 (128 GB) - Blue", "price": "₹74,900", "source": "Amazon", "link": "amazon.in", "deal_score": "9.0/10"}
            ],
            "lunch": [
                {"title": "Tasty Bites - Thali Special", "price": "₹150", "source": "Zomato", "link": "zomato.com", "deal_score": "9.2/10"},
                {"title": "Subway - Sub of the Day", "price": "₹199", "source": "Subway", "link": "subway.com", "deal_score": "8.5/10"},
                {"title": "Pizza Hut - Personal Pan Pizza", "price": "₹249", "source": "Pizza Hut", "link": "pizzahut.co.in", "deal_score": "7.0/10"}
            ]
        }

    def search(self, query):
        query_lower = query.lower()
        results = []
        
        for key, items in self.mock_db.items():
            if key in query_lower:
                results.extend(items)
                
        if not results:
            return [{"title": f"Search results for '{query}'", "snippet": "No specific deals found.", "source": "Web", "deal_score": "N/A"}]
            
        return results
