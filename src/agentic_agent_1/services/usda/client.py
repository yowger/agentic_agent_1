import os

import httpx


class USDAClient:
    BASE_URL = "https://api.nal.usda.gov/fdc/v1"

    def __init__(self):
        self.api_key = os.getenv("FDC_API_KEY")

        if not self.api_key:
            raise ValueError("FDC_API_KEY is missing from environment variables.")

    async def search_foods(self, query: str) -> list[dict]:
        """Search USDA FoodData Central for matching foods."""

        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.post(
                f"{self.BASE_URL}/foods/search",
                params={"api_key": self.api_key},
                json={
                    "query": query,
                    "dataType": ["Foundation", "SR Legacy"],
                    "pageSize": 5,
                },
            )

            response.raise_for_status()
            data = response.json()

        return data.get("foods", [])

    async def get_food(self, fdc_id: int) -> dict:
        """Retrieve detailed information for a food."""

        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(
                f"{self.BASE_URL}/food/{fdc_id}",
                params={"api_key": self.api_key},
            )

            response.raise_for_status()
            return response.json()

    async def get_food_protein(self, query: str) -> dict:
        """Search for a food and retrieve its protein content."""

        foods = await self.search_foods(query)

        if not foods:
            return {
                "found": False,
                "message": f"No USDA food results found for '{query}'.",
            }

        selected_food = foods[0]

        food_details = await self.get_food(selected_food["fdcId"])

        protein = None

        for item in food_details.get("foodNutrients", []):
            nutrient = item.get("nutrient", {})

            if nutrient.get("id") == 1003:
                protein = {
                    "amount": item.get("amount"),
                    "unit": nutrient.get("unitName"),
                }
                break

        return {
            "found": True,
            "food": food_details.get("description"),
            "fdc_id": food_details.get("fdcId"),
            "data_type": food_details.get("dataType"),
            "protein_per_100g": protein,
            "source": "USDA FoodData Central",
        }