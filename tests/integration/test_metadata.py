import pytest

from agentic_agent_1.chains.question_plan import question_plan_chain

metadata_test_cases = [
    (
        "Explain carbohydrates according to WHO's 2023 guidelines.",
        {"organization": "WHO", "publication_year": 2023},
    ),
    (
        "Explain saturated fat according to WHO.",
        {"organization": "WHO", "publication_year": None},
    ),
    (
        "Explain carbohydrates.",
        {"organization": None, "publication_year": None},
    ),
]


@pytest.mark.parametrize(
    "question, expected_metadata",
    metadata_test_cases,
)
def test_question_plan_metadata_filters(question, expected_metadata):
    result = question_plan_chain.invoke({
        "question": question
    })

    task = result.tasks[0]
    actual_metadata = task.metadata_filter.model_dump()

    assert actual_metadata == expected_metadata


def test_metadata_filters_are_independent_per_task():
    result = question_plan_chain.invoke({
        "question": (
            "Explain carbohydrates according to WHO's 2023 guidelines "
            "and how much protein is in two eggs?"
        )
    })

    retrieve_task = next(
        task for task in result.tasks
        if task.route == "retrieve"
    )

    nutrition_task = next(
        task for task in result.tasks
        if task.route == "nutrition_api"
    )

    assert retrieve_task.metadata_filter.organization == "WHO"
    assert retrieve_task.metadata_filter.publication_year == 2023

    assert nutrition_task.metadata_filter.organization is None
    assert nutrition_task.metadata_filter.publication_year is None
