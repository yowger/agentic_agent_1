from agentic_agent_1.graph.state import AgentState


def aggregate_node(state: AgentState) -> dict:
    print("--- AGGREGATE TASK RESULTS ---")

    return {
        "aggregated_context": {
            "task_results": state.get("task_results", [])
        }
    }
