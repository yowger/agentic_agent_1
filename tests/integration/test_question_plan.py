import pytest

from agentic_agent_1.chains.question_plan import question_plan_chain


test_cases = [
    (
        "What are carbohydrates?",
        ["retrieve"],
    ),
    (
        "How much protein is in two large eggs?",
        ["nutrition_api"],
    ),
    (
        "What are the health benefits of eggs?",
        ["retrieve"],
    ),
    (
        "How many calories are in 100g of chicken breast?",
        ["nutrition_api"],
    ),

    (
        "What are the health benefits of eggs and how much protein do they contain?",
        ["retrieve", "nutrition_api"],
    ),
    (
        "Is chicken breast healthy and how much protein does it contain?",
        ["retrieve", "nutrition_api"],
    ),
    (
        "How much protein is in two eggs and what are carbohydrates?",
        ["nutrition_api", "retrieve"],
    ),

    (
        "Who is Naruto?",
        ["out_of_scope"],
    ),
    (
        "Explain machine learning.",
        ["out_of_scope"],
    ),

    (
        "How much protein is in two eggs and what is React?",
        ["nutrition_api"],
    ),
    (
        "Explain the health benefits of vegetables and how does Python work?",
        ["retrieve"],
    ),
    (
        "How many calories are in an apple and explain machine learning.",
        ["nutrition_api"],
    ),
    
]


@pytest.mark.parametrize(
    "question, expected_routes",
    test_cases,
)
def test_question_plan_routes(question, expected_routes):
    result = question_plan_chain.invoke({
        "question": question
    })

    actual_routes = [task.route for task in result.tasks]

    assert actual_routes == expected_routes
    assert len(result.tasks) == len(expected_routes)
