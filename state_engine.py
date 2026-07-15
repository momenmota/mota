from __future__ import annotations


class StateEngine:

    def __init__(self):

        self.state = {}

    def update(self, event):

        subject = event.subject

        if event.verb == "دخل":

            self.state.setdefault(subject, {})

            self.state[subject]["inside"] = True

            self.state[subject]["location"] = event.location

        elif event.verb == "خرج":

            self.state.setdefault(subject, {})

            self.state[subject]["inside"] = False

            self.state[subject]["location"] = None

        elif event.verb in ("قتل", "توفي", "مات"):

            self.state.setdefault(subject, {})

            self.state[subject]["alive"] = False

        elif event.verb in ("ولد",):

            self.state.setdefault(subject, {})

            self.state[subject]["alive"] = True

    def get(self, subject):

        return self.state.get(subject, {})

    def all(self):

        return self.state