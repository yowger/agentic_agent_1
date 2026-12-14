from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.chains.retrieval_grader import retrieval_grader
from agentic_agent_1.graph.utils.stream import emit_status


async def grade_documents_node(state: AgentState) -> dict:
    print("--- GRADE DOCUMENTS NODE ---")

    emit_status("Grading retrieved documents")

    retrieved_tasks = state.get("retrieved_tasks", [])

    grading_inputs = []
    document_mapping = []

    for task_index, task in enumerate(retrieved_tasks):
        for document in task["documents"]:
            grading_inputs.append({
                "question": task["question"],
                "document": document.page_content,
            })
            document_mapping.append(task_index)

    if not grading_inputs:
        return {
            "task_results": [],
            "graded_tasks": [
                {
                    "question": task["question"],
                    "has_relevant_documents": False,
                }
                for task in retrieved_tasks
            ],
        }

    scores = await retrieval_grader.abatch(
        grading_inputs,
        config={"max_concurrency": 5},
    )

    relevant_documents = [[] for _ in retrieved_tasks]

    documents = [
        document
        for task in retrieved_tasks
        for document in task["documents"]
    ]

    for document, task_index, score in zip(
        documents,
        document_mapping,
        scores,
    ):
        if score.binary_score.lower() == "yes":
            relevant_documents[task_index].append(document)

    task_results = []
    graded_tasks = []

    for task, documents in zip(retrieved_tasks, relevant_documents):
        has_relevant_documents = bool(documents)

        # print(f"Question: {task['question']}")
        # print(f"Relevant documents: {len(documents)}")

        graded_tasks.append({
            "question": task["question"],
            "has_relevant_documents": has_relevant_documents,
        })

        if has_relevant_documents:
            task_results.append({
                "question": task["question"],
                "route": "retrieve",
                "documents": documents,
            })

    return {
        "task_results": task_results,
        "graded_tasks": graded_tasks,
    }
