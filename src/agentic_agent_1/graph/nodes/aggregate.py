from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.graph.utils.stream import emit_sources
from agentic_agent_1.graph.utils.build_sources import build_sources


def aggregate_node(state: AgentState) -> dict:
    print("--- AGGREGATE NODE ---")

    task_results = state.get("task_results", [])

    print("task_results:", task_results)

    sources = build_sources(task_results)

    print("found sources:", sources)

    if sources:
        emit_sources(sources)

    return {
        "aggregated_context": {
            "task_results": task_results
        },
        "sources": sources,
    }
