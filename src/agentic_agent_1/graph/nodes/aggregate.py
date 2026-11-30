from agentic_agent_1.graph.state import AgentState


def aggregate_node(state: AgentState) -> dict:
    print("--- AGGREGATE NODE ---")

    task_results = state.get("task_results", [])

    return {
        "aggregated_context": {
            "task_results": task_results
        }
    }
