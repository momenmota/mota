class GapDetector:

    def detect(self, case):

        gaps = []

        if not case.events:

            gaps.append("No events")

        if not case.evidences:

            gaps.append("No evidence")

        if not case.entities:

            gaps.append("No entities")

        return gaps