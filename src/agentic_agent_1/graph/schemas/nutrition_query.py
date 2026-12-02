from pydantic import BaseModel, Field


class NutritionQuery(BaseModel):
    food_query: str | None = Field(
        default=None,
        description=(
            "Normalized food name suitable for searching USDA FoodData "
            "Central. Example: 'egg, whole'."
        ),
    )

    nutrients: list[str] = Field(
        default_factory=list,
        description=(
            "All requested nutrients, using standardized names such as "
            "protein, calories, carbohydrates, total fat, sodium, "
            "fiber, and vitamin C."
        ),
    )

    quantity: float | None = Field(
        default=None,
        description="Requested food quantity, if explicitly provided.",
    )

    unit: str | None = Field(
        default=None,
        description=(
            "Food serving unit, such as egg, large egg, cup, slice, "
            "gram, or piece."
        ),
    )
