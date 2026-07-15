import re

from core.models.token import Token
from core.models.token_list import TokenList


class Tokenizer:

    TOKEN_PATTERN = re.compile(r"\S+")

    def tokenize(self, text: str) -> TokenList:

        tokens = []

        for index, match in enumerate(self.TOKEN_PATTERN.finditer(text)):

            tokens.append(

                Token(
                    text=match.group(),
                    index=index,
                    start=match.start(),
                    end=match.end(),
                    normalized=match.group()
                )

            )

        return TokenList(tokens=tokens)