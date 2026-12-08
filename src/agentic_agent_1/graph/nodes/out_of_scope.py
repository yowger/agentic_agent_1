from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.chains.generate import generation_chain


def out_of_scope_node(state: AgentState) -> dict:
    print("--- OUT OF SCOPE NODE ---")

    question = state["question"]
    tasks = state.get("tasks", [])

    context = state.get("aggregated_context", {})
    task_results = context.get("task_results", [])

    print(f"Number of task results: {len(task_results)}")

    unsupported_tasks = [
        task for task in tasks
        if task.route == "unsupported"
    ]

    unsupported_requests = [
        task.unsupported_reason
        or f"The requested capability for '{task.question}' is not currently supported."
        for task in unsupported_tasks
    ]

    response = generation_chain.invoke({
        "question": question,
        "unsupported_requests": unsupported_requests,
    })

    return {"generation": response.content}
