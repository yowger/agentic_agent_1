from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.graph.utils.stream import emit_status
from agentic_agent_1.services.usda.instance import get_usda_client


async def nutrition_api_node(state: AgentState) -> dict:
    print("--- NUTRITION API NODE ---")
    emit_status("Searching nutrition knowledge...")

    question = state["task_question"]
    food_query = state["food_query"]
    nutrients = state["nutrients"]

    nutrition_data = await get_usda_client().get_food_nutrients(
        query=food_query,
        nutrients=nutrients,
    )

    return {
        "task_results": [
            {
                "question": question,
                "route": "nutrition_api",
                "nutrition_data": nutrition_data,
            }
        ]
    }
