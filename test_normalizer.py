from engines.parser.normalizer import ArabicNormalizer


def test_normalize():

    n = ArabicNormalizer()

    text = "إِنَّ المُتَّهَمَ ذَهَبَ إِلَى القَرْيَةِ."

    result = n.normalize(text)

    assert result == "ان المتهم ذهب الي القريه."