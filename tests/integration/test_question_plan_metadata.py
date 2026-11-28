import pytest

from agentic_agent_1.chains.question_plan import question_plan_chain


metadata_test_cases = [
    (
        "What are carbohydrates?",
        [{}],
    ),
    (
        "Explain carbohydrates according to WHO's 2023 guidelines.",
        [
            {
                "organization": "WHO",
                "publication_year": 2023,
            }
        ],
    ),
    (
        "Explain WHO's 2023 guidelines for carbohydrates and WHO's 2020 recommendations for saturated fat.",
        [
            {
                "organization": "WHO",
                "publication_year": 2023,
            },
            {
                "organization": "WHO",
                "publication_year": 2020,
            },
        ],
    ),
    (
        "How much protein is in two eggs?",
        [{}],
    ),
]


@pytest.mark.parametrize(
    "question, expected_filters",
    metadata_test_cases,
)
def test_question_plan_metadata_filters(question, expected_filters):
    result = question_plan_chain.invoke({
        "question": question
    })

    actual_filters = [
        task.metadata_filter.model_dump(exclude_none=True)
        for task in result.tasks
    ]

    assert actual_filters == expected_filters
