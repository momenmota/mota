from core.models.vehicle import Vehicle


def test_vehicle():

    car = Vehicle(

        color="أسود",

        manufacturer="BMW"

    )

    assert car.color == "أسود"

    assert car.manufacturer == "BMW"