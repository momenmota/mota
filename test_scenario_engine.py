from engines.reasoning.scenario_engine import ScenarioEngine

from core.models.case import Case
from core.models.event import Event


def test_scenario():

    case = Case()

    case.events.append(
        Event(
            verb="دخل",
            subject="سامي",
        )
    )

    result = ScenarioEngine().build(case)

    assert len(result) == 1
    assert result[0]["name"] == "Primary Scenario"