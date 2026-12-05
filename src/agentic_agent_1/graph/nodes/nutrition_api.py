
from agentic_agent_1.graph.state import AgentState
from agentic_agent_1.services.usda.client import USDAClient

usda_client = USDAClient()


async def nutrition_api_node(state: AgentState) -> dict:
    print("--- NUTRITION API NODE ---")

    question = state["task_question"]
    food_query = state["food_query"]
    nutrients = state["nutrients"]

    nutrition_data = await usda_client.get_food_nutrients(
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
