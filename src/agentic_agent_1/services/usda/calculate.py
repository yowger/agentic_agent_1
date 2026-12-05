def calculate_nutrients(
    nutrients_per_100g: dict,
    weight_in_grams: float,
) -> dict:

    calculated = {}

    for nutrient, data in nutrients_per_100g.items():

        amount = data.get("amount")
        unit = data.get("unit")

        if amount is None:
            continue

        calculated[nutrient] = {
            "amount": round(
                amount * weight_in_grams / 100,
                2,
            ),
            "unit": unit,
        }

    return calculated

# TODO add a function to calculate nutrients for multiple foods