from engines.reasoning.scenario_ranker import ScenarioRanker


def test_rank():

    scenarios = [
        {"name": "B", "confidence": 0.40},
        {"name": "A", "confidence": 0.90},
        {"name": "C", "confidence": 0.10},
    ]

    result = ScenarioRanker().rank(scenarios)

    assert result[0]["name"] == "A"
    assert result[1]["name"] == "B"
    assert result[2]["name"] == "C"