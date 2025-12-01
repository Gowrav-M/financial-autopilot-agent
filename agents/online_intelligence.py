from agents.base_agent import Agent
# Assuming SearchEngine is moved to tools or utils, or kept in root. 
# The prompt said "remove unused...". I should move search_engine to utils or tools.
# Let's put it in tools/search_tool.py for now, or just import from root if I keep it.
# But I should clean up root. So I'll move search_engine logic here or to tools.
# I'll create tools/search_tool.py.

from tools.search_tool import SearchEngine

class OnlineIntelligenceAgent(Agent):
    def __init__(self):
        super().__init__("Online Intelligence")
        self.engine = SearchEngine()
        
    def process(self, message, context):
        query = message.replace("search for", "").replace("find", "").strip()
        results = self.engine.search(query)
        response = f"Here's what I found for '{query}':\n"
        for r in results:
            deal_score = r.get('deal_score', '')
            response += f"- **{r['title']}**: {r.get('price', 'N/A')} ({r['source']}) {deal_score}\n"
        return response
