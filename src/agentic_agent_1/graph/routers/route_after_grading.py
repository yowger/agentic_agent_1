from langgraph.types import Send

from agentic_agent_1.graph.consts import AGGREGATE, WEB_SEARCH
from agentic_agent_1.graph.state import AgentState


def route_after_grading(state: AgentState):
    print("--- ROUTE AFTER GRADING ---")

    graded_tasks = state.get("graded_tasks", [])

    tasks_without_relevant_docs = [
        task
        for task in graded_tasks
        if not task["has_relevant_documents"]
    ]

    if not tasks_without_relevant_docs:
        return AGGREGATE

    return [
        Send(
            WEB_SEARCH,
            {
                "question": state["question"],
                "task_question": task["question"],
            },
        )
        for task in tasks_without_relevant_docs
    ]
