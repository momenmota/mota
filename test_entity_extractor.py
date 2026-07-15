from engines.entity.entity_extractor import EntityExtractor
from engines.parser.tokenizer import Tokenizer


def test_entity_extractor():

    tokenizer = Tokenizer()

    tokens = tokenizer.tokenize(

        "قال الشاهد أحمد محمد إن المتهم سامي علي دخل المصنع."

    )

    extractor = EntityExtractor()

    entities = extractor.extract(tokens)

    assert len(entities) >= 3