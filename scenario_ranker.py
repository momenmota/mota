from __future__ import annotations


class ScenarioRanker:

    def rank(self, scenarios):

        return sorted(
            scenarios,
            key=lambda s: s.get("confidence", 0),
            reverse=True,
        )