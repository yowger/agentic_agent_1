from ddgs import DDGS
from ddgs.exceptions import DDGSException
from langchain_core.documents import Document

from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.graph.utils.stream import emit_status


def web_search_node(state: AgentState) -> dict:
    print("--- WEB SEARCH NODE ---")
    # print("State keys:", state.keys())
    # print("Task question:", state.get("task_question"))

    emit_status("Searching the web for relevant information")

    question = state["task_question"]
    documents = []

    try:
        results = DDGS().text(
            query=question,
            max_results=5,
        ) or []

        # print(f"Retrieved {len(results)} web results")

        for result in results:
            body = result.get("body", "").strip()

            if not body:
                continue

            documents.append(
                Document(
                    page_content=body,
                    metadata={
                        "source": result.get("href", ""),
                        "title": result.get("title", ""),
                        "source_type": "web",
                    },
                )
            )

    except DDGSException as error:
        print(f"--- WEB SEARCH FAILED: {error} ---")

    # print(f"--- WEB DOCUMENTS: {len(documents)} ---")

    return {
        "task_results": [
            {
                "question": question,
                "route": "web_search",
                "web_documents": documents,
            }
        ]
    }
