
import pytest

from agentic_agent_1.chains.question_plan import question_plan_chain


test_cases = [
    (
        "How much protein is in two eggs?",
        ["protein"],
    ),
    (
        "How many calories are in an apple?",
        ["calories"],
    ),
    (
        "How much protein and fat are in eggs?",
        ["protein", "total fat"],
    ),
    (
        "How many calories, carbohydrates, and fiber are in an apple?",
        ["calories", "carbohydrates", "fiber"],
    ),
    (
        "How much sodium and sugar are in milk?",
        ["sodium", "sugar"],
    ),
    (
        "How much protein, saturated fat, and cholesterol are in beef?",
        ["protein", "saturated fat", "cholesterol"],
    ),
    (
        "What are the vitamin C, calcium, and iron contents of spinach?",
        ["vitamin C", "calcium", "iron"],
    ),
    (
        "Compare the protein, carbohydrates, and total fat in rice.",
        ["protein", "carbohydrates", "total fat"],
    ),
]


@pytest.mark.parametrize(
    "question, expected_nutrients",
    test_cases,
)
def test_nutrition_query_nutrients(question, expected_nutrients):
    print(f"\nSTARTING: {question}")

    result = question_plan_chain.invoke({
        "question": question
    })

    print(f"FINISHED: {question}")

    nutrition_task = next(
        task for task in result.tasks
        if task.route == "nutrition_api"
    )

    actual_nutrients = nutrition_task.nutrition_query.nutrients

    assert actual_nutrients == expected_nutrients
