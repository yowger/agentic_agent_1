from langgraph.types import Send

from agentic_agent_1.graph.consts import (
    RETRIEVE,
    NUTRITION_API,
    OUT_OF_SCOPE,
)
from agentic_agent_1.graph.state import AgentState


def route_dispatch_node(state: AgentState) -> list[Send]:
    """Dispatch individual tasks to their corresponding workers."""

    print("--- DISPATCH TASKS ---")

    tasks = state["tasks"]

    relevant_tasks = [
        task for task in tasks
        if task.route in ("retrieve", "nutrition_api")
    ]

    if not relevant_tasks:
        return [
            Send(
                OUT_OF_SCOPE,
                {"question": state["question"],
                 "tasks": tasks,
                 },

            )
        ]

    sends: list[Send] = []

    for task in relevant_tasks:
        if task.route == "retrieve":
            sends.append(
                Send(
                    RETRIEVE,
                    {
                        "question": state["question"],
                        "task_question": task.question,
                        "metadata_filter": task.metadata_filter.model_dump(
                            exclude_none=True
                        ),
                    },
                )
            )

        elif task.route == "nutrition_api":
            sends.append(
                Send(
                    NUTRITION_API,
                    {
                        "question": state["question"],
                        "task_question": task.question,
                        "food_query": task.food_query,
                    },
                )
            )

    return sends
