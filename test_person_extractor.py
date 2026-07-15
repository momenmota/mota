from engines.entity.person_extractor import PersonExtractor
from engines.parser.tokenizer import Tokenizer


def test_person_extractor():

    tokenizer = Tokenizer()

    tokens = tokenizer.tokenize(

        "قال الشاهد أحمد محمد إن المتهم سامي علي دخل المصنع."

    )

    extractor = PersonExtractor()

    entities = extractor.extract(tokens)

    labels = [e.label for e in entities]

    assert "PERSON" in labels

    assert "LEGAL_ROLE" in labels

    assert any(
        e.metadata.get("role") == "suspect"
        for e in entities
    )

    assert any(
        e.metadata.get("role") == "witness"
        for e in entities
    )