class EvidenceAnalyzer:

    def analyze(self, case):

        return {
            "count": len(case.evidences),
            "linked": len(case.evidences),
            "unlinked": 0,
        }