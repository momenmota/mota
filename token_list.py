from pydantic import Field

from core.models.base import JusticeBaseModel
from core.models.token import Token


class TokenList(JusticeBaseModel):

    tokens: list[Token] = Field(default_factory=list)

    def __iter__(self):
        return iter(self.tokens)

    def __len__(self):
        return len(self.tokens)