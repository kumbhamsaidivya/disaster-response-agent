class MappingAgent:
    def __init__(self, map_tool):
        self.map_tool = map_tool

    def generate_map(self, query):
        print("[MappingAgent] Generating map...")
        return self.map_tool.run(query)
