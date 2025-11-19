class CoordinatorAgent:
    def __init__(self, memory, search_agent, mapping_agent, resource_agent):
        self.memory = memory
        self.search_agent = search_agent
        self.mapping_agent = mapping_agent
        self.resource_agent = resource_agent

    def run(self, user_input):
        self.memory.save("last_user_input", user_input)

        print("\n[Coordinator] Understanding request...")

        if "location" in user_input.lower():
            return self.mapping_agent.generate_map(user_input)

        elif "survivor" in user_input.lower() or "search" in user_input.lower():
            return self.search_agent.search(user_input)

        elif "resource" in user_input.lower() or "help" in user_input.lower():
            return self.resource_agent.plan_resources(user_input)

        else:
            return "I can help with maps, survivor search, and resource allocation."
