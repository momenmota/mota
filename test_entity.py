from core.models.entity import Entity
from core.models.entity_list import EntityList


def test_entity():

    entity = Entity(

        text="سامي",

        label="PERSON",

        start=0,

        end=4

    )

    entities = EntityList()

    entities.add(entity)

    assert len(entities) == 1

    assert entities.entities[0].label == "PERSON"

    assert entities.entities[0].text == "سامي"