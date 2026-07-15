from rapidfuzz import fuzz


class EntityResolver:
    """
    Responsible for detecting duplicate entities.
    """

    def is_same_person(self, a: str, b: str) -> bool:

        score = fuzz.ratio(a, b)

        return score >= 90