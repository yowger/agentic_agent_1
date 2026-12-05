from agentic_agent_1.graph.nodes.aggregate import aggregate_node


def test_aggregate_node():
    task_results = [
        {
            "question": "How much protein is in eggs?",
            "route": "nutrition_api",
            "nutrition_data": {
                "found": True,
                "food": "Egg, whole, raw, fresh",
                "nutrients_per_100g": {
                    "protein": {"amount": 12.56, "unit": "G"}
                },
            },
        },
        {
            "question": "What are the health benefits of protein?",
            "route": "retrieve",
            "documents": ["Mock nutrition document"],
        },
    ]

    state = {
        "task_results": task_results,
    }

    result = aggregate_node(state)

    assert "aggregated_context" in result
    assert result["aggregated_context"]["task_results"] == task_results
    assert len(result["aggregated_context"]["task_results"]) == 2


def test_aggregate_node_empty_results():
    state = {
        "task_results": [],
    }

    result = aggregate_node(state)

    assert result["aggregated_context"]["task_results"] == []
