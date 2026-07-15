from engines.entity.weapon_extractor import WeaponExtractor
from engines.parser.tokenizer import Tokenizer


def test_weapon_extractor():

    tokenizer = Tokenizer()

    tokens = tokenizer.tokenize("كان يحمل مسدس.")

    extractor = WeaponExtractor()

    entities = extractor.extract(tokens)

    assert len(entities) == 1

    assert entities.entities[0].label == "WEAPON"