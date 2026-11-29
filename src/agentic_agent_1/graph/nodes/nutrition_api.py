from agentic_agent_1.graph.state import AgentState


def nutrition_api_node(state: AgentState):
    "--- NUTRITION API NODE ---"

    question = state["task_question"]

    nutrition_data = "dummy data fow no"

    return {
        "task_results": [
            {
                "question": question,
                "route": "nutrition_api",
                "nutrition_data": nutrition_data,
            }
        ]
    }
