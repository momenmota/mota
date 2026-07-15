import re
import unicodedata


class ArabicNormalizer:
    """
    Normalize Arabic legal text before parsing.
    """

    _ARABIC_MAP = str.maketrans({
        "أ": "ا",
        "إ": "ا",
        "آ": "ا",
        "ى": "ي",
        "ؤ": "و",
        "ئ": "ي",
        "ة": "ه",
    })

    def normalize(self, text: str) -> str:

        if not text:
            return ""

        text = unicodedata.normalize("NFKC", text)

        text = text.translate(self._ARABIC_MAP)

        text = re.sub(r"[ًٌٍَُِّْـ]", "", text)

        text = re.sub(r"\s+", " ", text)

        return text.strip()