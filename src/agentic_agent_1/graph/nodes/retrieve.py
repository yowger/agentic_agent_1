from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.graph.utils.stream import emit_status


def retrieve_node(state: AgentState, runtime) -> dict:
    print("--- RETRIEVE TASK ---")

    emit_status("Searching nutrition knowledge")

    question = state["task_question"]
    metadata_filter = state.get("metadata_filter", {})

    vectorstore = runtime.context["vectorstore"]
    documents = vectorstore.similarity_search(
        query=question,
        k=4,
        filter=metadata_filter or None,
    )

    return {
        "retrieved_tasks": [
            {
                "question": question,
                "documents": documents,
            }
        ]
    }
