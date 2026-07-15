from __future__ import annotations

from .state_engine import StateEngine


class RuleEngine:

    def __init__(self):

        self.state_engine = StateEngine()

        self.rules = [
            self._entered_place,
            self._left_place,
            self._weapon_used,
            self._victim_dead,
        ]

    def apply(self, case):

        state = {}

        for event in case.events:

            for rule in self.rules:
                rule(event, state)

            self.state_engine.update(event)

        return {
            "rules": state,
            "entities": self.state_engine.all(),
        }

    def _entered_place(self, event, state):

        if event.verb == "دخل":

            state[f"{event.subject}_inside"] = True
            state[f"{event.subject}_location"] = event.location

    def _left_place(self, event, state):

        if event.verb == "خرج":

            state[f"{event.subject}_inside"] = False
            state[f"{event.subject}_location"] = None

    def _weapon_used(self, event, state):

        if event.verb in (
            "أطلق",
            "أطلق النار",
            "طعن",
            "ضرب",
        ):

            state["weapon_used"] = True

    def _victim_dead(self, event, state):

        if event.verb in (
            "توفي",
            "مات",
            "قتل",
        ):

            state["victim_dead"] = True