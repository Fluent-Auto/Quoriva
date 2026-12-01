# Quoriva Brain - Community Version

class Quoriva:
    def __init__(self, memory=None):
        self.memory = memory

    def think(self, user_input):
        # Community version: simple logic
        # Full reasoning lives in quoriva-core (private)
        return f"I heard you: {user_input}. I am learning to decide."

    def search_web(self, query, lang="en"):
        # Plug Tavily / search API here
        return None
