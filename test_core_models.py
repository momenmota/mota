from core.models.event import Event
from core.models.entity import Entity
from core.models.case import Case


def test_core_models():

    event = Event(

        title="دخول",

        subject="سامي"

    )

    entity = Entity(

        name="سامي",

        entity_type="PERSON"

    )

    case = Case(

        title="اختبار"

    )

    case.events.append(event)

    case.entities.append(entity)

    assert len(case.events) == 1

    assert len(case.entities) == 1