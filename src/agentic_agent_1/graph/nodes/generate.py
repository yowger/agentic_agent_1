from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.chains.generate import generation_chain


def generate_node(state: AgentState) -> AgentState:
    print("--- GENERATE NODE ---")

    question = state["question"]

    context = state.get("aggregated_context", {})
    task_results = context.get("task_results", [])

    formatted_context = ""

    for i, result in enumerate(task_results, start=1):
        task_question = result["question"]
        route = result["route"]

        formatted_context += (
            f"\n\n[Task {i}]\n"
            f"Question: {task_question}\n"
            f"Source: {route}\n"
        )

        documents = result.get("documents", [])

        for j, doc in enumerate(documents, start=1):
            metadata = doc.metadata

            formatted_context += (
                f"\n[Document {j}]\n"
                f"Title: {metadata.get('title', 'Unknown title')}\n"
                f"Organization: {metadata.get('organization', 'Unknown organization')}\n"
                f"Page: {metadata.get('page_label', 'Unknown page')}\n"
                f"Content: {doc.page_content}\n"
            )

        nutrition_data = result.get("nutrition_data")

        if nutrition_data is not None:
            formatted_context += (
                f"\nNutrition API Data:\n{nutrition_data}\n"
            )

        web_documents = result.get("web_documents", [])

        for j, doc in enumerate(web_documents, start=1):
            metadata = doc.metadata

            formatted_context += (
                f"\n[Web Source {j}]\n"
                f"Title: {metadata.get('title', 'Unknown title')}\n"
                f"URL: {metadata.get('source', 'Unknown URL')}\n"
                f"Content: {doc.page_content}\n"
            )

    if not task_results:
        return {
            "generation": (
                "I couldn't find enough information to answer "
                "your question reliably."
            )
        }

    response = generation_chain.invoke({
        "question": question,
        "context": formatted_context,
    })

    return {
        "generation": response.content
    }
