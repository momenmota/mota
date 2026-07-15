class SuspectDetector:

    def detect(self, case):

        suspects = []

        for entity in case.entities:

            role = (
                entity.metadata.get("role", "")
                if entity.metadata
                else ""
            )

            if role.lower() == "suspect":

                suspects.append(entity)

        return suspects