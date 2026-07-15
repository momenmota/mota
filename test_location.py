from core.models.location import Location
from core.enums.location_type import LocationType


def test_create_location():

    location = Location(
        name="المستودع 14",
        location_type=LocationType.WAREHOUSE
    )

    assert location.name == "المستودع 14"