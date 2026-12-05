
from dotenv import load_dotenv
import os
import httpx

load_dotenv()


class USDAClient:
    BASE_URL = "https://api.nal.usda.gov/fdc/v1"

    NUTRIENT_IDS = {
        "protein": 1003,
        "total fat": 1004,
        "carbohydrates": 1005,
        "calories": 1008,
        "sodium": 1093,
        "fiber": 1079,
        "calcium": 1087,
        "iron": 1089,
        "potassium": 1092,
        "vitamin c": 1162,
        "cholesterol": 1253,
        "saturated fat": 1258,
        "trans fat": 1257,
        "sugar": 2000,
    }

    def __init__(self):
        self.api_key = os.getenv("FDC_API_KEY")

        if not self.api_key:
            raise ValueError(
                "FDC_API_KEY is missing from environment variables."
            )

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

    async def get_food_nutrients(
        self,
        query: str,
        nutrients: list[str],
    ) -> dict:
        """Retrieve only the requested nutrients for a food."""

        foods = await self.search_foods(query)

        if not foods:
            return {
                "found": False,
                "message": f"No USDA food results found for '{query}'.",
            }

        selected_food = foods[0]

        food_details = await self.get_food(
            selected_food["fdcId"]
        )

        requested_nutrients = {
            nutrient.lower(): self.NUTRIENT_IDS.get(nutrient.lower())
            for nutrient in nutrients
        }

        extracted_nutrients = {}

        for item in food_details.get("foodNutrients", []):
            nutrient = item.get("nutrient", {})
            nutrient_id = nutrient.get("id")

            for name, requested_id in requested_nutrients.items():
                if requested_id is not None and nutrient_id == requested_id:
                    extracted_nutrients[name] = {
                        "amount": item.get("amount"),
                        "unit": nutrient.get("unitName"),
                    }

        missing_nutrients = [
            name
            for name, nutrient_id in requested_nutrients.items()
            if nutrient_id is None or name not in extracted_nutrients
        ]

        return {
            "found": True,
            "food": food_details.get("description"),
            "fdc_id": food_details.get("fdcId"),
            "data_type": food_details.get("dataType"),
            "nutrients_per_100g": extracted_nutrients,
            "missing_nutrients": missing_nutrients,
            "source": "USDA FoodData Central",
        }
