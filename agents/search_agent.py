class SearchAgent:
    def __init__(self, search_tool):
        self.search_tool = search_tool

    def search(self, query):
        print("[SearchAgent] Searching for latest updates...")
        return self.search_tool.run(query)
