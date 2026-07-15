from core.models.entity_list import EntityList

from engines.entity.location_extractor import LocationExtractor
from engines.entity.person_extractor import PersonExtractor
from engines.entity.vehicle_extractor import VehicleExtractor
from engines.entity.weapon_extractor import WeaponExtractor


class EntityExtractor:

    def __init__(self):

        self.person = PersonExtractor()
        self.location = LocationExtractor()
        self.vehicle = VehicleExtractor()
        self.weapon = WeaponExtractor()

    def extract(self, tokens):

        result = EntityList()

        extractors = [

            self.person,
            self.location,
            self.vehicle,
            self.weapon

        ]

        for extractor in extractors:

            for entity in extractor.extract(tokens):

                result.add(entity)

        return result