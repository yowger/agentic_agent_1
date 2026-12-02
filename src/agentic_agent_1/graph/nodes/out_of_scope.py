from agentic_agent_1.graph.state import AgentState


def out_of_scope_node(state: AgentState) -> dict:
    print("--- OUT OF SCOPE NODE ---")

    tasks = state.get("tasks", [])

    unsupported_tasks = [
        task for task in tasks
        if task.route == "unsupported"
    ]

    if unsupported_tasks:
        reasons = [
            task.unsupported_reason
            or "This requested capability is not currently supported."
            for task in unsupported_tasks
        ]

        return {
            "generation": " ".join(reasons)
        }

    return {
        "generation": (
            "I'm a food and nutrition assistant, "
            "so I can only help with nutrition-related questions."
        )
    }
