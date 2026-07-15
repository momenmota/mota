from core.models.person import Person
from core.enums.person_role import PersonRole


def test_create_person():

    person = Person(
        full_name="محمد أحمد",
        role=PersonRole.WITNESS
    )

    assert person.full_name == "محمد أحمد"
    assert person.role == PersonRole.WITNESS