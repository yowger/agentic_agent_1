from langchain_core.messages import AIMessage

from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.chains.generate import generation_chain
from agentic_agent_1.graph.utils.stream import emit_status


async def generate_node(state: AgentState) -> dict:
    print("--- GENERATE NODE ---")
    emit_status("Generating response")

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

    context_parts = []

    for i, result in enumerate(task_results, start=1):
        context_parts.append(
            f"\n{'=' * 40}\n"
            f"[Task {i}]\n"
            f"Question: {result['question']}\n"
            f"Source: {result['route']}\n"
        )

        for j, doc in enumerate(result.get("documents", []), start=1):
            metadata = doc.metadata

            context_parts.append(
                f"\n[Knowledge Base Document {j}]\n"
                f"Title: {metadata.get('title', 'Unknown title')}\n"
                f"Organization: {metadata.get('organization', 'Unknown organization')}\n"
                f"Page: {metadata.get('page_label', 'Unknown page')}\n"
                f"Content: {doc.page_content}\n"
            )

        nutrition_data = result.get("nutrition_data")

        if nutrition_data:
            context_parts.append(
                f"\n[Nutrition API Data]\n{nutrition_data}\n"
            )

        for j, doc in enumerate(result.get("web_documents", []), start=1):
            metadata = doc.metadata

            context_parts.append(
                f"\n[Web Search Result {j}]\n"
                f"Title: {metadata.get('title', 'Unknown title')}\n"
                f"URL: {metadata.get('source', 'Unknown URL')}\n"
                f"Content: {doc.page_content}\n"
            )

        if not (result.get("documents") or result.get("web_documents") or result.get("nutrition_data")):
            context_parts.append(
                "\n[No information was found for this question.]\n")

    formatted_context = "".join(context_parts)

    has_context = any(
        result.get("documents")
        or result.get("web_documents")
        or result.get("nutrition_data")
        for result in task_results
    )

    if not has_context and not unsupported_requests:
        generation = (
            "I couldn't find enough reliable information "
            "to answer your question."
        )

        return {
            "generation": generation,
            "conversation_history": [
                AIMessage(content=generation)
            ],
        }

    generation_parts = []

    async for chunk in generation_chain.astream({
        "question": question,
        "context": formatted_context,
        "unsupported_requests": unsupported_requests,
    }):
        if isinstance(chunk.content, str):
            generation_parts.append(chunk.content)

    generation = "".join(generation_parts)

    return {
        "generation": generation,
        "conversation_history": [
            AIMessage(content=generation)
        ],
    }
