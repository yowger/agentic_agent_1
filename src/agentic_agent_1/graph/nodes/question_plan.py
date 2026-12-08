from agentic_agent_1.graph.state import AgentState

from agentic_agent_1.chains.question_plan import question_plan_chain


def question_plan_node(state: AgentState) -> AgentState:
    print("--- ROUTE QUERY NODE ---")
    # print(f"Question: {state['question']}")
    question = state["question"]

    result = question_plan_chain.invoke(
        {"question": question})

    for task in result.tasks:
        print(f"Question: {task.question}")
        print(f"Route: {task.route}")
        print(f"Metadata: {task.metadata_filter}")

    return {
        "tasks": result.tasks
    }
