from agents.coordinator_agent import CoordinatorAgent
from agents.search_agent import SearchAgent
from agents.mapping_agent import MappingAgent
from agents.resource_agent import ResourceAgent

from tools.google_search_tool import GoogleSearchTool
from tools.map_generation_tool import MapGenerationTool
from tools.resource_planning_tool import ResourcePlanningTool

from memory.session_memory import SessionMemory
from utils.context_compactor import compact_context
from utils.evaluator import AgentEvaluator


def build_system():
    memory = SessionMemory()

    search_agent = SearchAgent(GoogleSearchTool())
    mapping_agent = MappingAgent(MapGenerationTool())
    resource_agent = ResourceAgent(ResourcePlanningTool())

    coordinator = CoordinatorAgent(memory, search_agent, mapping_agent, resource_agent)
    return coordinator


if __name__ == "__main__":
    coordinator = build_system()
    evaluator = AgentEvaluator()

    print("=== Disaster Response Multi-Agent Assistant ===")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        compacted_input = compact_context(user_input)

        result = coordinator.run(compacted_input)

        print("Assistant:", result)

        print("[Evaluation]:", evaluator.evaluate(user_input, result))
