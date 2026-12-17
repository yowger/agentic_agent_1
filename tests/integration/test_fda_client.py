import pytest

from agentic_agent_1.services.usda.instance import get_usda_client


@pytest.mark.asyncio
async def test_search_foods():
    client = get_usda_client()

    foods = await client.search_foods("egg")

    assert isinstance(foods, list)
    assert len(foods) > 0
    assert "fdcId" in foods[0]


@pytest.mark.asyncio
async def test_get_food_nutrients_single():
    client = get_usda_client()

    result = await client.get_food_nutrients(
        query="egg",
        nutrients=["protein"],
    )

    assert result["found"] is True
    assert result["food"] is not None
    assert "protein" in result["nutrients_per_100g"]
    assert result["source"] == "USDA FoodData Central"


@pytest.mark.asyncio
async def test_get_food_nutrients_multiple():
    client = get_usda_client()

    result = await client.get_food_nutrients(
        query="egg",
        nutrients=["protein", "total fat", "calories"],
    )

    assert result["found"] is True

    nutrients = result["nutrients_per_100g"]

    assert "protein" in nutrients
    assert "total fat" in nutrients
    assert "calories" in nutrients


@pytest.mark.asyncio
async def test_get_food_nutrients_missing():
    client = get_usda_client()

    result = await client.get_food_nutrients(
        query="egg",
        nutrients=["unknown nutrient"],
    )

    assert result["found"] is True
    assert "unknown nutrient" in result["missing_nutrients"]


@pytest.mark.asyncio
async def test_food_not_found():
    client = get_usda_client()

    result = await client.get_food_nutrients(
        query="nonexistentfoodxyz123",
        nutrients=["protein"],
    )

    assert result["found"] is False
