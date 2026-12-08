from langgraph.graph import END

from agentic_agent_1.graph.consts import GENERATE
from agentic_agent_1.graph.state import AgentState


def route_after_aggregate(state: AgentState):
    print("--- ROUTE AFTER AGGREGATE ---")

    expected = sum(
        1
        for task in state.get("tasks", [])
        if task.route in ("retrieve", "nutrition_api")
    )
    received = len(state.get("task_results", []))

    if received < expected:
        print(f"--- WAITING ({received}/{expected}) ---")
        return END

    return GENERATE
