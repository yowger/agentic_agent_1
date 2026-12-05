
import pytest
from unittest.mock import AsyncMock, patch

from agentic_agent_1.graph.nodes.nutrition_api import nutrition_api_node


@pytest.mark.asyncio
async def test_nutrition_api_node():
    state = {
        "task_question": "How much protein and fat are in eggs?",
        "food_query": "egg, whole",
        "nutrients": ["protein", "total fat"],
    }

    mock_result = {
        "found": True,
        "food": "Egg, whole, raw, fresh",
        "fdc_id": 171287,
        "data_type": "SR Legacy",
        "nutrients_per_100g": {
            "protein": {
                "amount": 12.56,
                "unit": "G",
            },
            "total fat": {
                "amount": 9.51,
                "unit": "G",
            },
        },
        "missing_nutrients": [],
        "source": "USDA FoodData Central",
    }

    with patch(
        "agentic_agent_1.graph.nodes.nutrition_api.usda_client.get_food_nutrients",
        new_callable=AsyncMock,
    ) as mock_get_food_nutrients:

        mock_get_food_nutrients.return_value = mock_result

        result = await nutrition_api_node(state)

    print("\n========== NUTRITION API NODE RESULT ==========")
    print(result)

    mock_get_food_nutrients.assert_awaited_once_with(
        query="egg, whole",
        nutrients=["protein", "total fat"],
    )

    assert len(result["task_results"]) == 1

    task_result = result["task_results"][0]

    assert task_result["question"] == state["task_question"]
    assert task_result["route"] == "nutrition_api"
    assert task_result["nutrition_data"] == mock_result
