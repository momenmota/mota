from __future__ import annotations

from .scenario_ranker import ScenarioRanker


class ScenarioEngine:

    def __init__(self):
        self.ranker = ScenarioRanker()

    def build(self, case):

        scenarios = []

        events = case.events

        if not events:
            return []

        scenario = {
            "name": "Primary Scenario",
            "events": events,
            "confidence": 1.0,
        }

        scenarios.append(scenario)

        return self.ranker.rank(scenarios)