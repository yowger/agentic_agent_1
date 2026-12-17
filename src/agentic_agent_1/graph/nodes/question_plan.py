from agentic_agent_1.graph.utils.stream import emit_status

from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.chains.question_plan import question_plan_chain
from agentic_agent_1.graph.utils.format_history import format_conversation_history


def question_plan_node(state: AgentState) -> AgentState:
    print("--- ROUTE QUERY NODE ---")

    emit_status("Analyzing question")

    question = state["question"]
    history = format_conversation_history(
        state.get("conversation_history", [])
    )

    result = question_plan_chain.invoke(
        {
            "question": question,
            "conversation_history": history
        }
    )

    for task in result.tasks:
        print(f"Question: {task.question}")
        print(f"Route: {task.route}")
        print(f"Metadata: {task.metadata_filter}")

    emit_status("Question analyzed.")

    return {
        "tasks": result.tasks
    }
