from core.models.base import JusticeBaseModel


class Crime(JusticeBaseModel):

    name: str

    legal_article: str

    suspects: list[str] = []

    evidence: list[str] = []

    probability: float = 0