class RecommendationEngine:

    def build(
        self,
        case,
        suspects,
        witnesses,
        evidence,
        gaps,
        consistency,
    ):

        recommendations = []

        if gaps:

            recommendations.append(
                "Collect missing evidence."
            )

        if not witnesses:

            recommendations.append(
                "Interview witnesses."
            )

        if not suspects:

            recommendations.append(
                "Identify suspects."
            )

        if not case.timeline:

            recommendations.append(
                "Build timeline."
            )

        return recommendations