
import pytest

from agentic_agent_1.chains.question_plan import question_plan_chain


route_test_cases = [
    # Single retrieve task
    # ("What are carbohydrates?", ["retrieve"]),
    # ("What are the health benefits of eggs?", ["retrieve"]),

    # # Single nutrition API task
    # ("How much protein is in two large eggs?", ["nutrition_api"]),
    # ("How many calories are in 100g of chicken breast?", ["nutrition_api"]),

    # # Multiple tasks
    # (
    #     "What are the health benefits of eggs and how much protein do they contain?",
    #     ["retrieve", "nutrition_api"],
    # ),
    # (
    #     "Is chicken breast healthy and how much protein does it contain?",
    #     ["retrieve", "nutrition_api"],
    # ),
    # (
    #     "How much protein is in two eggs and what are carbohydrates?",
    #     ["nutrition_api", "retrieve"],
    # ),

    # # Out of scope
    # ("Who is Naruto?", ["out_of_scope"]),
    # ("Explain machine learning.", ["out_of_scope"]),

    # Mixed nutrition and unrelated questions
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

    # Unsupported
    ("Show me a picture of healthy fats.", ["unsupported"]),
    ("Play an audio explanation of carbohydrates.", ["unsupported"]),

    # Supported + unsupported
    (
        "What are carbohydrates? Also show me a picture of them.",
        ["retrieve", "unsupported"],
    ),
]


@pytest.mark.parametrize(
    "question, expected_routes",
    route_test_cases,
)
def test_question_plan_routes(question, expected_routes):
    result = question_plan_chain.invoke({
        "question": question
    })

    actual_routes = [task.route for task in result.tasks]

    assert actual_routes == expected_routes
    assert len(result.tasks) == len(expected_routes)


def test_unsupported_task_has_reason():
    result = question_plan_chain.invoke({
        "question": "Show me a picture of healthy fats."
    })

    unsupported_tasks = [
        task for task in result.tasks
        if task.route == "unsupported"
    ]

    assert len(unsupported_tasks) == 1
    assert unsupported_tasks[0].unsupported_reason is not None
    assert unsupported_tasks[0].unsupported_reason.strip() != ""


def test_supported_tasks_have_no_unsupported_reason():
    result = question_plan_chain.invoke({
        "question": "What are carbohydrates?"
    })

    for task in result.tasks:
        if task.route != "unsupported":
            assert task.unsupported_reason is None

# All passed using openai 4o-mini model