from langchain_core.messages import AIMessage

from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.chains.generate import generation_chain
from agentic_agent_1.graph.utils.stream import emit_status


async def out_of_scope_node(state: AgentState) -> dict:
    print("--- OUT OF SCOPE NODE ---")

    emit_status("Checking question scope")

    question = state["question"]
    tasks = state.get("tasks", [])

    unsupported_tasks = [
        task for task in tasks
        if task.route in ("unsupported", "out_of_scope")
    ]

    unsupported_requests = [
        task.unsupported_reason
        or f"The question '{task.question}' is outside the supported nutrition scope."
        for task in unsupported_tasks
    ]

    generation_parts = []

    async for chunk in generation_chain.astream({
        "question": question,
        "context": "",
        "unsupported_requests": unsupported_requests,
    }):
        if isinstance(chunk.content, str) and chunk.content:
            generation_parts.append(chunk.content)

    generation = "".join(generation_parts)

    print(generation)

    return {
        "generation": generation,
        "conversation_history": [
            AIMessage(content=generation)
        ],
    }
