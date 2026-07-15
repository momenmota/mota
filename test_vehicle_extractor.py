from engines.entity.vehicle_extractor import VehicleExtractor
from engines.parser.tokenizer import Tokenizer


def test_vehicle_extractor():

    tokenizer = Tokenizer()

    tokens = tokenizer.tokenize("استقل سيارة سوداء.")

    extractor = VehicleExtractor()

    entities = extractor.extract(tokens)

    assert len(entities) == 1

    assert entities.entities[0].label == "VEHICLE"