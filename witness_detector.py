class WitnessDetector:

    def detect(self, case):

        witnesses = []

        for entity in case.entities:

            role = (
                entity.metadata.get("role", "")
                if entity.metadata
                else ""
            )

            if role.lower() == "witness":

                witnesses.append(entity)

        return witnesses