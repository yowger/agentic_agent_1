
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from agentic_agent_1.graph.nodes.generate import generate_node


def test_generate_node():
    state = {
        "question": "How much protein is in eggs?",
        "tasks": [],
        "aggregated_context": {
            "task_results": [
                {
                    "question": "How much protein is in eggs?",
                    "route": "nutrition_api",
                    "nutrition_data": {
                        "found": True,
                        "food": "Egg, whole, raw, fresh",
                        "nutrients_per_100g": {
                            "protein": {
                                "amount": 12.56,
                                "unit": "G",
                            }
                        },
                        "missing_nutrients": [],
                        "source": "USDA FoodData Central",
                    },
                }
            ]
        },
    }

    expected_answer = (
        "Eggs contain approximately 12.56 g of protein per 100 g."
    )

    mock_response = MagicMock()
    mock_response.content = expected_answer

    mock_chain = MagicMock()
    mock_chain.invoke.return_value = mock_response

    with patch(
        "agentic_agent_1.graph.nodes.generate.generation_chain",
        mock_chain,
    ):
        result = generate_node(state)

    mock_chain.invoke.assert_called_once()

    chain_input = mock_chain.invoke.call_args.args[0]

    assert chain_input["question"] == state["question"]
    assert "Egg, whole, raw, fresh" in chain_input["context"]
    assert "12.56" in chain_input["context"]
    assert chain_input["unsupported_requests"] == []

    assert result["generation"] == expected_answer


def test_generate_node_no_context():
    state = {
        "question": "How much protein is in eggs?",
        "tasks": [],
        "aggregated_context": {
            "task_results": []
        },
    }

    with patch(
        "agentic_agent_1.graph.nodes.generate.generation_chain"
    ) as mock_chain:
        result = generate_node(state)

    assert "generation" in result
    assert "couldn't find enough reliable information" in (
        result["generation"]
    )
    mock_chain.invoke.assert_not_called()


def test_generate_node_unsupported_request():
    state = {
        "question": "Can you analyze a food photo?",
        "tasks": [
            SimpleNamespace(
                route="unsupported",
                question="Analyze this food photo",
                unsupported_reason="Image analysis is not supported.",
            )
        ],
        "aggregated_context": {
            "task_results": []
        },
    }

    mock_response = MagicMock()
    mock_response.content = (
        "I can't analyze food photos at the moment."
    )

    mock_chain = MagicMock()
    mock_chain.invoke.return_value = mock_response

    with patch(
        "agentic_agent_1.graph.nodes.generate.generation_chain",
        mock_chain,
    ):
        result = generate_node(state)

    assert result["generation"] == mock_response.content

    chain_input = mock_chain.invoke.call_args.args[0]

    assert "Image analysis is not supported." in (
        chain_input["unsupported_requests"]
    )
