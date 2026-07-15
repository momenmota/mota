import re


class SentenceSplitter:
    """
    Splits Arabic legal text into logical sentences.
    """

    PATTERN = re.compile(r"[.!؟\n]+")

    def split(self, text: str) -> list[str]:

        if not text:
            return []

        parts = self.PATTERN.split(text)

        result = []

        for part in parts:

            sentence = part.strip()

            if sentence:

                result.append(sentence)

        return result