from engines.entity.location_extractor import LocationExtractor
from engines.parser.tokenizer import Tokenizer


def test_location_extractor():

    tokenizer = Tokenizer()

    tokens = tokenizer.tokenize("دخل سامي مصنع القاهرة.")

    extractor = LocationExtractor()

    entities = extractor.extract(tokens)

    assert len(entities) >= 1