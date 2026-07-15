from __future__ import annotations


class InferenceEngine:

    def infer(self, state):

        facts = []

        entities = state.get("entities", {})

        for person, data in entities.items():

            if data.get("inside"):

                location = data.get("location")

                if location:

                    facts.append(
                        f"{person} كان داخل {location}"
                    )

            if data.get("alive") is False:

                facts.append(
                    f"{person} متوفى"
                )

        return facts