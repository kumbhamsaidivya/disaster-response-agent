class ResourceAgent:
    def __init__(self, resource_tool):
        self.resource_tool = resource_tool

    def plan_resources(self, query):
        print("[ResourceAgent] Planning required resources...")
        return self.resource_tool.run(query)
